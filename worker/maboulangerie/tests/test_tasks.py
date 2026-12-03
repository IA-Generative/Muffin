"""The task the extraction worker sends (app/tasks.py), with Maboulangerie and S3 played."""

import io
from types import SimpleNamespace

import pytest
from PIL import Image

from app import maboulangerie, tasks
from app import storage as storage_module
from app.config import settings
from app.contracts import PageLayout


class FakeClient:
    def __init__(self, output=None, error=None):
        self.output, self.error, self.calls = output, error, []

    def run(self, service, task, input, params=None, timeout=None, poll_interval=None):
        self.calls.append((service, task, input, params, timeout, poll_interval))
        if self.error:
            raise self.error
        return self.output


@pytest.fixture
def fake_storage(monkeypatch):
    fake = SimpleNamespace(image_size=lambda key: (1654, 2339))
    monkeypatch.setattr(tasks, "storage", fake)
    return fake


def test_the_page_is_sent_to_the_layout_task_and_comes_back_as_a_page_layout(monkeypatch, fake_storage):
    client = FakeClient(
        {
            "s3_key": "k",
            "bboxes": [
                {"x": 0.1, "y": 0.1, "width": 0.8, "height": 0.1, "score": 0.9, "label": "doc_title"},
                {"x": 0.1, "y": 0.3, "width": 0.8, "height": 0.4, "score": 0.9, "label": "text"},
            ],
        }
    )
    monkeypatch.setattr(maboulangerie, "get_client", lambda: client)

    result = tasks.layout_page.run("doc-1", 3, "ocr-pages/doc-1/page-3.png")

    page = PageLayout.model_validate(result)
    assert (page.document_id, page.page_number, page.width_px, page.height_px) == ("doc-1", 3, 1654, 2339)
    assert [r.type.value for r in page.regions] == ["title", "text"]
    ((service, task, input, params, timeout, poll),) = client.calls
    assert (service, task, input) == ("Layout", "layout", {"s3_key": "ocr-pages/doc-1/page-3.png"})
    # The lowest score of any type is asked for: the filter by type is done here.
    assert params == {"threshold": 0.3}
    assert (timeout, poll) == (settings.MABOULANGERIE_TASK_TIMEOUT_SECONDS, settings.MABOULANGERIE_POLL_SECONDS)


def test_an_error_of_maboulangerie_fails_the_task_there_is_no_fallback(monkeypatch, fake_storage):
    monkeypatch.setattr(maboulangerie, "get_client", lambda: FakeClient(error=ConnectionError("down")))
    with pytest.raises(ConnectionError):
        tasks.layout_page.run("doc-1", 1, "k")


def test_the_service_and_the_task_are_the_settings(monkeypatch, fake_storage):
    monkeypatch.setattr(settings, "MABOULANGERIE_LAYOUT_SERVICE", "OCR")
    monkeypatch.setattr(settings, "MABOULANGERIE_LAYOUT_TASK", "layout")
    client = FakeClient({"s3_key": "k", "bboxes": []})
    monkeypatch.setattr(maboulangerie, "get_client", lambda: client)
    tasks.layout_page.run("doc-1", 1, "k")
    assert client.calls[0][:2] == ("OCR", "layout")


def test_the_task_is_consumed_on_the_layout_queue_under_the_name_the_extraction_worker_sends():
    assert tasks.layout_page.name == "app.tasks.layout_page"
    assert tasks.layout_page.app.conf.task_default_queue == settings.LAYOUT_QUEUE_NAME == "document_layout"


# --- the size of the image, read from its head ---


def _png(width, height) -> bytes:
    out = io.BytesIO()
    Image.new("RGB", (width, height), "white").save(out, format="PNG")
    return out.getvalue()


class FakeS3:
    def __init__(self, data):
        self.data, self.requests = data, []

    def get_object(self, Bucket, Key, Range=None):  # noqa: N803 - boto3's names
        self.requests.append(Range)
        data = self.data
        if Range:
            data = data[: int(Range.split("-")[1]) + 1]
        return {"Body": io.BytesIO(data)}


def _storage(data):
    store = object.__new__(storage_module.RustFsStorage)
    store._client = FakeS3(data)
    return store


def test_the_size_is_read_from_the_head_of_the_image():
    store = _storage(_png(1654, 2339))
    assert store.image_size("k") == (1654, 2339)
    assert store._client.requests == ["bytes=0-65535"]


def test_the_whole_image_is_read_when_its_head_is_not_enough():
    store = _storage(b"not an image at all")
    with pytest.raises(Exception):  # noqa: B017 - nothing can read it, and it was tried whole
        store.image_size("k")
    assert store._client.requests == ["bytes=0-65535", None]
