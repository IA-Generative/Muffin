"""The text of a scanned page read by Maboulangerie's OCR service, in place of the ocr pod (OCR_READER=maboulangerie).

The pod reads the regions the layout found and answers lines and words. Maboulangerie's task reads the whole image
and answers boxes with their text, relative to the image. `MaboulangerieOcr` sends the page to it and gives back an
object that looks like a Celery result (ready, successful, result, revoke, forget), so that the reader of the pages
(app/ocr/scanned.py) polls it as it polls a pod; `to_page_text` rebuilds the pod's PageText from the boxes: each one
goes to the text region of the layout that holds it, and the ones that fall in no text region (a table, an image, a
header) are dropped, as the pod masks them.

The client is the one of maboulangerie-sdk. The service and the task are settings (MABOULANGERIE_OCR_SERVICE and
MABOULANGERIE_OCR_TASK): the OCR will be one service with a task for each step."""

from typing import Any

from loguru import logger

from app.config import settings
from app.ocr.contracts import Box, OcrLine, PageText, Region, RegionText

MODEL_VERSION = "maboulangerie"


def _inside(region: Region, x: float, y: float) -> bool:
    box = region.box
    return box.x_min <= x <= box.x_max and box.y_min <= y <= box.y_max


def _area(region: Region) -> float:
    return (region.box.x_max - region.box.x_min) * (region.box.y_max - region.box.y_min)


def _line(bbox: dict) -> OcrLine:
    x, y = float(bbox["x"]), float(bbox["y"])
    box = Box(
        x_min=min(max(x, 0.0), 1.0),
        y_min=min(max(y, 0.0), 1.0),
        x_max=min(max(x + float(bbox["width"]), 0.0), 1.0),
        y_max=min(max(y + float(bbox["height"]), 0.0), 1.0),
    )
    return OcrLine(text=str(bbox["text"]).strip(), score=min(max(float(bbox.get("score", 1.0)), 0.0), 1.0), box=box)


def to_page_text(document_id: str, page_number: int, regions: list[dict], bboxes: list[dict]) -> PageText:
    """The PageText of the boxes Maboulangerie read on the page, given the `regions` of the layout (as dicts)."""
    text_regions = [region for region in map(Region.model_validate, regions) if region.type.is_text]
    lines: dict[int, list[OcrLine]] = {region.reading_order: [] for region in text_regions}
    for bbox in bboxes:
        if not str(bbox.get("text", "")).strip():
            continue
        line = _line(bbox)
        centre = ((line.box.x_min + line.box.x_max) / 2, (line.box.y_min + line.box.y_max) / 2)
        # The smallest region that holds the centre: a text region inside a larger one takes its own lines.
        holders = [region for region in text_regions if _inside(region, *centre)]
        if holders:
            lines[min(holders, key=_area).reading_order].append(line)
    found = [
        RegionText(region_order=order, lines=sorted(region_lines, key=lambda line: (line.box.y_min, line.box.x_min)))
        for order, region_lines in lines.items()
        if region_lines
    ]
    return PageText(document_id=document_id, page_number=page_number, regions=found, model_version=MODEL_VERSION)


class OcrJob:
    """One page sent to Maboulangerie, with the interface of the Celery result the reader polls."""

    def __init__(self, client: Any, task: Any, document_id: str, page_number: int, regions: list[dict]) -> None:
        self._client, self._task = client, task
        self._document_id, self._page_number, self._regions = document_id, page_number, regions
        self._value: dict | None = None
        self._error: str | None = None

    def ready(self) -> bool:
        if self._value is not None or self._error is not None:
            return True
        try:
            self._task = self._client.get_task(self._task)
        except Exception as error:
            # Not ready, not failed: a network hiccup is tried again at the next poll, and the stage's deadline stops
            # what never answers.
            logger.debug(f"Could not read the Maboulangerie task {self._task.id}: {error}")
            return False
        if not self._task.done:
            return False
        if self._task.status != "succeeded":
            self._error = self._task.error or "the task failed"
        else:
            try:
                bboxes = (self._task.output or {})["bboxes"]
                self._value = to_page_text(self._document_id, self._page_number, self._regions, bboxes).model_dump(
                    mode="json"
                )
            except (KeyError, TypeError, ValueError) as error:
                self._error = f"unexpected output: {error!r}"
        return True

    def successful(self) -> bool:
        return self._value is not None

    @property
    def result(self) -> Any:
        return self._value if self._value is not None else self._error

    def revoke(self) -> None:
        # Maboulangerie cannot cancel a task: it finishes, and nobody reads it.
        logger.debug(f"Maboulangerie task {self._task.id} left to finish, it cannot be revoked")

    def forget(self) -> None:
        pass


class MaboulangerieOcr:
    """Sends the pages to Maboulangerie. The client is made on the first page, so that nothing is needed (URL, key)
    while OCR_READER is "pod"."""

    def __init__(self, client: Any = None) -> None:
        self._client = client

    def _get_client(self) -> Any:
        if self._client is None:
            from maboulangerie_sdk.client import MaboulangerieClient

            self._client = MaboulangerieClient(
                settings.MABOULANGERIE_URL or None,
                settings.MABOULANGERIE_CLIENT_API_KEY.get_secret_value() or None,
            )
        return self._client

    def send(self, document_id: str, page_number: int, image_key: str, regions: list[dict]) -> OcrJob:
        client = self._get_client()
        task = client.run_task(
            settings.MABOULANGERIE_OCR_SERVICE,
            settings.MABOULANGERIE_OCR_TASK,
            {"s3_key": image_key},
            {"threshold": settings.MABOULANGERIE_OCR_MIN_SCORE},
        )
        return OcrJob(client, task, document_id, page_number, regions)
