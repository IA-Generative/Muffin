"""The description of the images and tables of a scanned page (#411).

Which regions are described (`select_regions`) - by Maboulangerie's Vlm service (app/ocr/maboulangerie.py), in French -
and what is written of it: `[Image : ...]` in the page's text, at the image's place in the reading order, and the end of
a table's marker. The descriptions are made while the page is read: the page is written once, with them. A description
that cannot be made never fails the page.

The service takes a page image and regions, and answers one description per region (contracts.py: PageDescriptions)."""

import re

from app.config import settings
from app.ocr.contracts import (
    PageLayout,
    RegionToDescribe,
    RegionType,
)


def select_regions(layout: PageLayout, table_orders: set[int], budget: int) -> list[RegionToDescribe]:
    """The regions to describe: the images at least CAPTION_MIN_PIXELS on their smaller side, and the tables read as
    tables (`table_orders`) when CAPTION_TABLES; the biggest first when there are more than CAPTION_MAX_PER_PAGE or than
    `budget` (what is left of the document's). In reading order."""
    candidates: list[tuple[float, RegionToDescribe]] = []
    for region in layout.regions:
        is_table = region.type is RegionType.TABLE and region.reading_order in table_orders
        if not (region.type is RegionType.IMAGE or (is_table and settings.CAPTION_TABLES)):
            continue
        width = (region.box.x_max - region.box.x_min) * layout.width_px
        height = (region.box.y_max - region.box.y_min) * layout.height_px
        if min(width, height) < settings.CAPTION_MIN_PIXELS:
            continue
        candidates.append(
            (
                width * height,
                RegionToDescribe(id=region.reading_order, box=region.box, kind="table" if is_table else "image"),
            )
        )
    keep = max(min(settings.CAPTION_MAX_PER_PAGE, budget), 0)
    biggest = sorted(candidates, key=lambda item: item[0], reverse=True)[:keep]
    return sorted((region for _, region in biggest), key=lambda region: region.id)


def clean(text: str) -> str:
    """A description fit for the page's text: on one line, no bracket (they close the block), cut at a word."""
    flat = re.sub(r"\s+", " ", text.replace("[", "(").replace("]", ")")).strip()
    if len(flat) > settings.CAPTION_MAX_CHARS:
        flat = flat[: settings.CAPTION_MAX_CHARS].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    return flat


def image_block(description: str) -> str:
    return f"[Image : {description}]"
