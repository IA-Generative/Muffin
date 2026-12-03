"""The regions of a page, from what Maboulangerie's layout task found: its boxes (relative to the image, from 0 to 1)
with a label of PP-DocLayoutV3, as the PageLayout the extraction worker expects of the layout pod (app/contracts.py).

What the pod had from the model and Maboulangerie does not say is rebuilt here: the size of the image (read from S3),
the reading order (`reading_order` below) and the title level (from the label). There is no polygon."""

from typing import Any

from app.config import settings
from app.contracts import Box, PageLayout, Region, RegionType

MODEL_VERSION = "maboulangerie-layout"

# The 25 labels of the model to what becomes of a region. A label that is not here is OTHER: kept, typed, and decided
# on by the assembler - never silently taken for text. The same table as the layout pod's.
LABEL_TO_TYPE: dict[str, RegionType] = {
    "abstract": RegionType.TEXT,
    "algorithm": RegionType.TEXT,
    "aside_text": RegionType.TEXT,
    "chart": RegionType.IMAGE,
    "content": RegionType.TEXT,
    "display_formula": RegionType.FORMULA,
    "doc_title": RegionType.TITLE,
    "figure_title": RegionType.CAPTION,
    "footer": RegionType.FOOTER,
    "footer_image": RegionType.FOOTER,
    "footnote": RegionType.TEXT,
    # The number beside a formula, and a formula inside a line: the text around them is read as a whole.
    "formula_number": RegionType.OTHER,
    "header": RegionType.HEADER,
    "header_image": RegionType.HEADER,
    "image": RegionType.IMAGE,
    "inline_formula": RegionType.OTHER,
    "number": RegionType.PAGE_NUMBER,
    "paragraph_title": RegionType.TITLE,
    "reference": RegionType.TEXT,
    "reference_content": RegionType.TEXT,
    "seal": RegionType.STAMP,
    "table": RegionType.TABLE,
    "text": RegionType.TEXT,
    "vertical_text": RegionType.TEXT,
    "vision_footnote": RegionType.TEXT,
}

# The title of the document, and a section's: the markdown of the page needs to tell them apart.
TITLE_LEVELS: dict[str, int] = {"doc_title": 1, "paragraph_title": 2}

Rect = tuple[float, float, float, float]


def region_type(label: str) -> RegionType:
    return LABEL_TO_TYPE.get(label, RegionType.OTHER)


def min_score() -> float:
    """The lowest score a region is asked for: the finer filter, by type, is `build_regions`'."""
    return min(settings.OCR_REGION_MIN_SCORE, settings.LAYOUT_TABLE_MIN_SCORE)


def _overlap(a: Rect, b: Rect) -> float:
    """The part of the smaller box that the other covers."""
    width = min(a[2], b[2]) - max(a[0], b[0])
    height = min(a[3], b[3]) - max(a[1], b[1])
    if width <= 0 or height <= 0:
        return 0.0
    smaller = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return width * height / smaller if smaller > 0 else 0.0


def _bands(indices: list[int], boxes: list[Rect], low: int, high: int) -> tuple[list[list[int]], float]:
    """The boxes cut into bands along one axis (`low`, `high`: the indices of its two edges in a box): a new band
    starts where no box of the previous ones reaches. With the widest empty gap between two bands."""
    ordered = sorted(indices, key=lambda i: boxes[i][low])
    groups = [[ordered[0]]]
    reach, widest = boxes[ordered[0]][high], 0.0
    for index in ordered[1:]:
        if boxes[index][low] >= reach:
            groups.append([index])
            widest = max(widest, boxes[index][low] - reach)
        else:
            groups[-1].append(index)
        reach = max(reach, boxes[index][high])
    return groups, widest


# A cut between columns wins over a cut between rows unless its gap is much narrower: two columns of paragraphs are
# read one after the other, not row by row.
_COLUMN_BIAS = 0.5


def _cut(indices: list[int], boxes: list[Rect]) -> list[int]:
    if len(indices) <= 1:
        return indices
    rows, row_gap = _bands(indices, boxes, 1, 3)
    columns, column_gap = _bands(indices, boxes, 0, 2)
    # A title above two columns joins them in the columns' projection: only the rows can be cut, the title goes first.
    if len(columns) > 1 and (len(rows) == 1 or column_gap >= row_gap * _COLUMN_BIAS):
        chosen = columns
    elif len(rows) > 1:
        chosen = rows
    else:
        return sorted(indices, key=lambda i: (boxes[i][1], boxes[i][0]))
    return [index for group in chosen for index in _cut(group, boxes)]


def reading_order(boxes: list[Rect]) -> list[int]:
    """The indices of the boxes in reading order, by recursive cuts along the empty bands of the page (XY-cut): the
    columns, or the rows when they cannot be cut or are far apart, then top to bottom and left to right for what no
    cut separates."""
    return _cut(list(range(len(boxes))), boxes)


def build_regions(items: list[dict[str, Any]], width: int, height: int) -> list[Region]:
    """The regions of the contract: the noise and the doubles dropped, the count capped, the reading order given.
    `items` are Maboulangerie's boxes (x, y, width, height between 0 and 1, score, label)."""
    kept: list[dict[str, Any]] = []
    for item in items:
        x_min, y_min = min(max(float(item["x"]), 0.0), 1.0), min(max(float(item["y"]), 0.0), 1.0)
        x_max = min(max(float(item["x"]) + float(item["width"]), 0.0), 1.0)
        y_max = min(max(float(item["y"]) + float(item["height"]), 0.0), 1.0)
        if min((x_max - x_min) * width, (y_max - y_min) * height) < settings.OCR_REGION_MIN_PIXELS:
            continue
        is_table = region_type(item["label"]) is RegionType.TABLE
        if float(item["score"]) < (settings.LAYOUT_TABLE_MIN_SCORE if is_table else settings.OCR_REGION_MIN_SCORE):
            continue
        kept.append({**item, "_box": (x_min, y_min, x_max, y_max)})

    # The best score first: of two regions that are one, it is the one that stays; and a cap drops the worst.
    unique: list[dict[str, Any]] = []
    for item in sorted(kept, key=lambda item: -float(item["score"])):
        if any(_overlap(item["_box"], other["_box"]) >= settings.LAYOUT_DUPLICATE_OVERLAP for other in unique):
            continue
        unique.append(item)
    unique = unique[: settings.OCR_MAX_REGIONS_PER_PAGE]

    ordered = [unique[index] for index in reading_order([item["_box"] for item in unique])]
    return [
        Region(
            type=region_type(item["label"]),
            score=min(max(float(item["score"]), 0.0), 1.0),
            reading_order=order,
            box=Box(x_min=item["_box"][0], y_min=item["_box"][1], x_max=item["_box"][2], y_max=item["_box"][3]),
            title_level=TITLE_LEVELS.get(item["label"]),
        )
        for order, item in enumerate(ordered)
    ]


def build_layout(
    document_id: str, page_number: int, items: list[dict[str, Any]], width: int, height: int
) -> PageLayout:
    return PageLayout(
        document_id=document_id,
        page_number=page_number,
        width_px=width,
        height_px=height,
        regions=build_regions(items, width, height),
        model_version=MODEL_VERSION,
    )
