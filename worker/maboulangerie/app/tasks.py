from loguru import logger

from app import layout, maboulangerie
from app.celery_app import celery_app
from app.config import settings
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
