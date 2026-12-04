from loguru import logger

from app import layout, maboulangerie, tables
from app.celery_app import celery_app
from app.config import settings
from app.contracts import Region
from app.storage import storage


@celery_app.task(name="app.tasks.layout_page")
def layout_page(document_id: str, page_number: int, image_key: str) -> dict:
    """The regions of a page - typed, with their boxes between 0 and 1, in reading order - as a PageLayout in JSON, as
    the layout pod answers it. An empty list of regions is a result, not an error."""
    width, height = storage.image_size(image_key)
    output = maboulangerie.run(
        settings.MABOULANGERIE_LAYOUT_SERVICE,
        settings.MABOULANGERIE_LAYOUT_TASK,
        {"s3_key": image_key},
        {"threshold": layout.min_score()},
    )
    page = layout.build_layout(document_id, page_number, output["bboxes"], width, height)
    logger.info(f"Layout of page {page_number} of {document_id}: {len(page.regions)} region(s)")
    return page.model_dump(mode="json")


@celery_app.task(name="app.tasks.table_regions")
def table_regions(document_id: str, page_number: int, image_key: str, regions: list[dict]) -> dict:
    """The tables of a page - their structure and the text of their cells - as a PageTables in JSON, as the table pod
    answers it. `regions` are the regions of the page's layout; only the tables are read. A table that cannot be read
    fails the task: there is no fallback."""
    page_regions = [Region.model_validate(region) for region in regions]
    asked = tables.bboxes_of(page_regions)
    output = maboulangerie.run(
        settings.MABOULANGERIE_TABLE_SERVICE,
        settings.MABOULANGERIE_TABLE_TASK,
        {"s3_key": image_key, "bboxes": [bbox for _, bbox in asked]},
        {"padding": settings.MABOULANGERIE_TABLE_PADDING},
    )
    page = tables.build_page_tables(document_id, page_number, [region for region, _ in asked], output)
    logger.info(f"Tables of page {page_number} of {document_id}: {len(page.tables)} read")
    return page.model_dump(mode="json")
