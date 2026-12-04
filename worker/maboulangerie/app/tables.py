"""The tables of a page, from what Maboulangerie's Tables service read: for each table region of the layout, its cells
(row, column, spans, text, box), as the PageTables the extraction worker expects of the table pod (app/contracts.py).

What the pod had and Maboulangerie does not say is rebuilt here: the header (the first row, when it is words over
rows of data) and the score. The service gives no score of its own, so a table is as reliable as it looks: one that has
a row with nothing in it, or a merged cell with nothing in it - what a structure the model made up looks like - is
held down under the extraction worker's OCR_TABLE_MIN_SCORE and kept as doubtful."""

import re
from typing import Any

from app.contracts import Box, PageTables, Region, RegionType, TableCell, TableStructure

MODEL_VERSION = "maboulangerie-tables"
TABLE_LABEL = "table"

# A cell that is a number, an amount, a date: how a header is told from the data under it.
_NUMBERISH = re.compile(r"^[\s\-+–−(]*[\d][\d\s.,:/%€$£)]*\s*[%€$£a-zA-Z]{0,3}$")


def bboxes_of(regions: list[Region]) -> list[tuple[Region, dict]]:
    """The table regions of a page, in reading order, with the box the service is asked to read."""
    tables = sorted((r for r in regions if r.type is RegionType.TABLE), key=lambda r: r.reading_order)
    return [
        (
            region,
            {
                "x": region.box.x_min,
                "y": region.box.y_min,
                "width": region.box.x_max - region.box.x_min,
                "height": region.box.y_max - region.box.y_min,
                "score": region.score,
                "label": TABLE_LABEL,
            },
        )
        for region in tables
    ]


def looks_like_header(first_row: list[str], has_more_rows: bool) -> bool:
    """Whether a table's first row is its header: there is something under it, each of its cells says something, and
    most of them are words rather than the numbers the rows under a header carry."""
    if not has_more_rows or not first_row or any(not text.strip() for text in first_row):
        return False
    numbers = sum(1 for text in first_row if _NUMBERISH.match(text.strip()))
    return numbers * 2 < len(first_row)


def _unit(value: float) -> float:
    return min(max(float(value), 0.0), 1.0)


def _box(bbox: dict | None) -> Box | None:
    if not bbox:
        return None
    x, y = _unit(bbox["x"]), _unit(bbox["y"])
    return Box(
        x_min=x,
        y_min=y,
        x_max=max(_unit(bbox["x"] + bbox["width"]), x),
        y_max=max(_unit(bbox["y"] + bbox["height"]), y),
    )


def _structure(region: Region, table: dict) -> TableStructure:
    n_rows, n_cols = int(table["row_count"]), int(table["column_count"])
    cells = [
        TableCell(
            row=cell["row"],
            col=cell["column"],
            row_span=min(max(cell.get("rowspan") or 1, 1), max(n_rows - cell["row"], 1)),
            col_span=min(max(cell.get("colspan") or 1, 1), max(n_cols - cell["column"], 1)),
            text=(cell.get("text") or "").strip(),
            box=_box(cell.get("bbox")),
        )
        for cell in table["cells"]
    ]
    first_row = [cell.text for cell in cells if cell.row == 0]
    rows_with_text = {cell.row + k for cell in cells if cell.text for k in range(cell.row_span)}
    empty_rows = n_rows - len(rows_with_text & set(range(n_rows)))
    empty_spans = sum(1 for cell in cells if not cell.text and (cell.row_span > 1 or cell.col_span > 1))
    return TableStructure(
        region_order=region.reading_order,
        n_rows=n_rows,
        n_cols=n_cols,
        cells=cells,
        has_header=looks_like_header(first_row, n_rows > 1),
        score=0.5 if empty_rows or empty_spans else 1.0,
    )


def build_page_tables(document_id: str, page_number: int, regions: list[Region], output: Any) -> PageTables:
    """`regions`: the table regions that were asked, in the order of the boxes sent; `output`: the service's answer.
    Raises when a table was not read, or when the answer is not what was asked."""
    # The positions, in the boxes sent, of the regions where no table could be read.
    failed = [int(position) for position in output.get("failed") or []]
    if failed:
        orders = [regions[position].reading_order for position in failed if 0 <= position < len(regions)]
        raise ValueError(f"Maboulangerie read no table in the region(s) {orders}")
    tables = []
    for table in output.get("tables") or []:
        index = int(table["index"])
        if not 0 <= index < len(regions):
            raise ValueError(f"Maboulangerie answered a table at {index}, {len(regions)} were asked")
        tables.append(_structure(regions[index], table))
    if len(tables) != len(regions):
        raise ValueError(f"Maboulangerie read {len(tables)} table(s) of the {len(regions)} asked")
    return PageTables(document_id=document_id, page_number=page_number, tables=tables, model_version=MODEL_VERSION)
