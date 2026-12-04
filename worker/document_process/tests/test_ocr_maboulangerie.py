"""The text of a scanned page read by Maboulangerie's OCR service (app/ocr/maboulangerie.py)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app import parsing, reuse
from app.config import settings
from app.ocr import maboulangerie, scanned
from app.ocr.contracts import Box, PageDescriptions, PageLayout, PageText, Region, RegionType
from app.ocr.maboulangerie import MaboulangerieOcr, MaboulangerieVision, OcrJob, VisionJob, to_page_text
from tests.test_ocr_scanned import (
    Clock,
    FakeApp,
    FakeReader,
    FakeResult,
    FakeStorage,
    _images,
    _pages,
    _parsed,
    _read,
    _result,
    _scan_stats,
    _shot,
)

TITLE = Box(x_min=0.1, y_min=0.05, x_max=0.9, y_max=0.15)
BODY = Box(x_min=0.1, y_min=0.2, x_max=0.9, y_max=0.6)
TABLE = Box(x_min=0.1, y_min=0.65, x_max=0.9, y_max=0.9)


def _regions(table_type=RegionType.TEXT):
    return [
        region.model_dump(mode="json")
        for region in [
            Region(type=RegionType.TITLE, score=0.9, reading_order=0, box=TITLE, title_level=1),
            Region(type=RegionType.TEXT, score=0.9, reading_order=1, box=BODY),
            Region(type=table_type, score=0.9, reading_order=2, box=TABLE),
        ]
    ]  # fmt: skip


def _bbox(x, y, text, width=0.2, height=0.03, score=0.9):
    return {"x": x, "y": y, "width": width, "height": height, "score": score, "text": text}


# --- the boxes become the pod's PageText ---


def test_each_box_goes_to_the_text_region_that_holds_it_in_reading_order():
    bboxes = [
        _bbox(0.5, 0.3, "droite"),
        _bbox(0.2, 0.08, "Facture"),
        _bbox(0.2, 0.3, "gauche"),
        _bbox(0.2, 0.4, "dessous"),
    ]
    text = to_page_text("doc-1", 2, _regions(), bboxes)

    assert (text.document_id, text.page_number, text.model_version) == ("doc-1", 2, "maboulangerie")
    assert [(region.region_order, [line.text for line in region.lines]) for region in text.regions] == [
        (0, ["Facture"]),
        (1, ["gauche", "droite", "dessous"]),
    ]


def test_a_box_in_a_region_that_is_not_text_is_dropped_as_the_pod_masks_it():
    regions = _regions(RegionType.TABLE)
    text = to_page_text("doc-1", 1, regions, [_bbox(0.2, 0.7, "cellule"), _bbox(0.2, 0.08, "Titre")])
    assert [(region.region_order, [line.text for line in region.lines]) for region in text.regions] == [(0, ["Titre"])]


def test_a_box_in_no_region_is_dropped_and_an_empty_one_too():
    text = to_page_text("doc-1", 1, _regions(), [_bbox(0.2, 0.95, "hors région"), _bbox(0.2, 0.3, "   ")])
    assert text.regions == []


def test_a_box_goes_to_the_smallest_region_that_holds_it():
    inner = Region(
        type=RegionType.TEXT, score=0.9, reading_order=3, box=Box(x_min=0.2, y_min=0.25, x_max=0.5, y_max=0.35)
    )
    regions = [*_regions(), inner.model_dump(mode="json")]
    text = to_page_text("doc-1", 1, regions, [_bbox(0.25, 0.28, "dedans", width=0.1)])
    assert [region.region_order for region in text.regions] == [3]


def test_the_boxes_are_kept_inside_the_page_and_the_score_too():
    text = to_page_text("doc-1", 1, _regions(), [_bbox(0.5, 0.3, "bord", width=0.6, score=1.2)])
    line = text.regions[0].lines[0]
    assert line.box.x_max == 1.0 and line.score == 1.0


# --- the job, polled like a Celery result ---


class FakeClient:
    """The SDK's client, played: a task that is done after `after` looks, with this status and output."""

    def __init__(self, status="succeeded", output=None, error=None, after=0, fails=False):
        self.status, self.output, self.error, self.after, self.fails = status, output, error, after, fails
        self.created = []
        self.looked = 0

    def run_task(self, service, task, input, params=None):
        self.created.append((service, task, input, params))
        return SimpleNamespace(id="t-1", status="pending", done=False, output=None, error=None)

    def get_task(self, task):
        self.looked += 1
        if self.fails:
            raise ConnectionError("down")
        if self.looked <= self.after:
            return SimpleNamespace(id="t-1", status="running", done=False, output=None, error=None)
        return SimpleNamespace(id="t-1", status=self.status, done=True, output=self.output, error=self.error)


def _job(client, regions=None):
    task = SimpleNamespace(id="t-1", status="pending", done=False)
    return OcrJob(client, task, "doc-1", 1, regions or _regions())


def test_a_job_is_ready_when_the_task_is_done_and_gives_the_pages_text():
    job = _job(FakeClient(output={"s3_key": "k", "bboxes": [_bbox(0.2, 0.08, "Facture")]}, after=1))
    assert not job.ready()
    assert job.ready() and job.successful()
    assert PageText.model_validate(job.result).regions[0].lines[0].text == "Facture"


def test_a_task_that_failed_gives_a_job_that_failed_with_its_error():
    job = _job(FakeClient(status="failed", error="not an image"))
    assert job.ready() and not job.successful()
    assert job.result == "not an image"


def test_an_output_that_is_not_boxes_fails_the_job():
    job = _job(FakeClient(output={"nope": 1}))
    assert job.ready() and not job.successful()
    assert "unexpected output" in job.result


def test_a_network_error_is_not_ready_yet_not_failed():
    job = _job(FakeClient(fails=True))
    assert not job.ready() and not job.successful()


def test_a_job_cannot_be_revoked_and_forgetting_it_is_harmless():
    job = _job(FakeClient(output={"bboxes": []}))
    job.revoke()
    job.forget()


# --- the page is sent as an S3 key with the threshold ---


def test_the_page_is_sent_to_the_service_and_task_of_the_settings(monkeypatch):
    monkeypatch.setattr(settings, "MABOULANGERIE_OCR_SERVICE", "OCR")
    monkeypatch.setattr(settings, "MABOULANGERIE_OCR_TASK", "ocr")
    monkeypatch.setattr(settings, "MABOULANGERIE_OCR_MIN_SCORE", 0.6)
    client = FakeClient()
    MaboulangerieOcr(client).send("doc-1", 3, "pages/doc-1/3.png", _regions())
    assert client.created == [("OCR", "ocr", {"s3_key": "pages/doc-1/3.png"}, {"threshold": 0.6})]


# --- the reader of the pages, with Maboulangerie in place of the ocr pod ---


class FakeOcr:
    def __init__(self, job_for):
        self.sent, self._job_for = [], job_for

    def send(self, document_id, number, image_key, regions):
        self.sent.append((document_id, number, image_key, regions))
        return self._job_for(number, regions)


def _reader(app, ocr, clock=None):
    clock = clock or Clock()
    return scanned.ScannedPageReader(app=app, storage=FakeStorage(), clock=clock, sleep=clock.sleep, ocr=ocr)


def _layout_with_distinct_boxes(args):
    document_id, number, _ = args
    regions = [
        Region(type=RegionType.TITLE, score=0.9, reading_order=0, box=TITLE, title_level=1),
        Region(type=RegionType.TEXT, score=0.9, reading_order=1, box=BODY),
    ]
    layout = PageLayout(
        document_id=document_id, page_number=number, width_px=1000, height_px=1000, regions=regions, model_version="l"
    )  # fmt: skip
    return FakeResult(layout.model_dump(mode="json"))


def test_the_text_of_a_page_is_read_by_maboulangerie_and_never_sent_to_the_ocr_pod():
    boxes = [_bbox(0.2, 0.08, "Facture 12"), _bbox(0.2, 0.3, "Un paragraphe")]
    ocr = FakeOcr(lambda number, regions: _job(FakeClient(output={"bboxes": boxes}), regions))
    app = FakeApp(layout=_layout_with_distinct_boxes)

    read, failed = _reader(app, ocr).read("doc-1", _pages(1), _images(1))

    assert failed == []
    assert read[1].markdown == "# Facture 12\n\nUn paragraphe"
    # Only the layout went to a pod; the regions of the layout went to Maboulangerie.
    assert [name for name, _ in app.sent] == ["app.tasks.layout_page"]
    assert [region["type"] for region in ocr.sent[0][3]] == ["title", "text"]


def test_a_task_that_failed_sends_the_page_to_the_fallback():
    ocr = FakeOcr(lambda number, regions: _job(FakeClient(status="failed", error="boom"), regions))
    read, failed = _reader(FakeApp(layout=_layout_with_distinct_boxes), ocr).read("doc-1", _pages(1), _images(1))
    assert read == {} and failed == [1]


def test_maboulangerie_unreachable_when_sending_sends_the_page_to_the_fallback():
    def unreachable(number, regions):
        raise ConnectionError("no route")

    read, failed = _reader(FakeApp(layout=_layout_with_distinct_boxes), FakeOcr(unreachable)).read(
        "doc-1", _pages(1), _images(1)
    )
    assert read == {} and failed == [1]


def test_a_page_where_maboulangerie_read_nothing_falls_back():
    ocr = FakeOcr(lambda number, regions: _job(FakeClient(output={"bboxes": []}), regions))
    read, failed = _reader(FakeApp(layout=_layout_with_distinct_boxes), ocr).read("doc-1", _pages(1), _images(1))
    assert read == {} and failed == [1]


def test_a_task_that_never_finishes_ends_with_the_deadline(monkeypatch):
    monkeypatch.setattr(settings, "OCR_STAGE_TIMEOUT_SECONDS", 10)
    ocr = FakeOcr(lambda number, regions: _job(FakeClient(after=10_000), regions))
    read, failed = _reader(FakeApp(layout=_layout_with_distinct_boxes), ocr).read("doc-1", _pages(1), _images(1))
    assert read == {} and failed == [1]


# --- which reader, and the fingerprint ---


def test_the_reader_is_part_of_the_fingerprint(monkeypatch):
    monkeypatch.setattr(settings, "OCR_ENGINE", "layout")
    before = reuse.extraction("h")
    monkeypatch.setattr(settings, "MABOULANGERIE_OCR_MIN_SCORE", 0.9)
    assert reuse.extraction("h") != before


def test_the_client_is_built_from_the_settings_on_the_first_page(monkeypatch):
    from pydantic import SecretStr

    monkeypatch.setattr(settings, "MABOULANGERIE_URL", "http://mab:8000")
    monkeypatch.setattr(settings, "MABOULANGERIE_CLIENT_API_KEY", SecretStr("mbc_test"))
    client = MaboulangerieOcr()._get_client()
    try:
        assert str(client._http.base_url).startswith("http://mab:8000")
        assert client._http.headers["x-api-key"] == "mbc_test"
    finally:
        client.close()


@pytest.mark.parametrize("name", ["MABOULANGERIE_URL", "MABOULANGERIE_OCR_SERVICE"])
def test_the_settings_exist(name):
    assert hasattr(settings, name) and maboulangerie


# --- no fallback ---


@pytest.fixture
def storage(monkeypatch):
    fake = MagicMock()
    monkeypatch.setattr("app.storage.storage", fake)
    return fake


@pytest.fixture(autouse=True)
def _layout_engine(monkeypatch):
    monkeypatch.setattr(settings, "OCR_ENGINE", "layout")
    monkeypatch.setattr(settings, "OCR_PAGE_WINDOW", 4)
    monkeypatch.setattr(settings, "OCR_STAGE_TIMEOUT_SECONDS", 100)
    monkeypatch.setattr(settings, "OCR_POLL_SECONDS", 1)
    monkeypatch.setattr(scanned, "raise_if_revoked", lambda: None)


def _scans(*numbers):
    pages_ = [_parsed(n, stats=_scan_stats()) for n in numbers]
    return _result(*pages_, screenshots=[_shot(n, 1654) for n in numbers])


def test_a_page_maboulangerie_did_not_read_fails_the_file(monkeypatch, storage):
    fallback = MagicMock()
    monkeypatch.setattr(parsing, "render_pages", fallback)
    reader = FakeReader(read={2: _read("lu")}, failed=[3])

    with pytest.raises(scanned.ScannedPagesNotRead, match="3"):
        scanned.read_scanned_pages("doc-1", b"pdf", _scans(2, 3), reader)
    fallback.assert_not_called()


def test_a_blank_page_is_kept_without_text_and_does_not_fail_the_file(monkeypatch, storage):
    fallback = MagicMock()
    monkeypatch.setattr(parsing, "render_pages", fallback)
    reader = FakeReader(read={2: _read("lu")}, failed=[3])
    reader.empty = {3}

    out = scanned.read_scanned_pages("doc-1", b"pdf", _scans(2, 3), reader)

    fallback.assert_not_called()
    assert [page.text for page in out.pages] == ["lu", ""]
    assert out.pages[1].layout_regions == [] and out.pages[1].layout_tables == []


def test_the_reader_tells_a_blank_page_from_a_page_that_broke():
    ocr = FakeOcr(lambda number, regions: _job(FakeClient(output={"bboxes": []}), regions))
    reader = _reader(FakeApp(layout=_layout_with_distinct_boxes), ocr)
    reader.read("doc-1", _pages(1), _images(1))
    assert reader.empty == {1}

    ocr = FakeOcr(lambda number, regions: _job(FakeClient(status="failed", error="boom"), regions))
    reader = _reader(FakeApp(layout=_layout_with_distinct_boxes), ocr)
    reader.read("doc-1", _pages(1), _images(1))
    assert reader.empty == set()


# --- the Vlm service describes the images and tables ---


def _to_describe():
    box = {"x_min": 0.1, "y_min": 0.2, "x_max": 0.6, "y_max": 0.5}
    return [{"id": 2, "box": box, "kind": "image"}, {"id": 5, "box": box, "kind": "table"}]


def test_the_regions_are_sent_to_the_vlm_service_as_boxes_with_the_language(monkeypatch):
    monkeypatch.setattr(settings, "MABOULANGERIE_VLM_LANGUAGE", "French")
    client = FakeClient()
    job = MaboulangerieVision(client).send("doc-1", 3, "ocr-pages/doc-1/page-3.png", _to_describe())

    ((service, task, input, params),) = client.created
    assert (service, task) == ("Vlm", "image")
    assert input["s3_key"] == "ocr-pages/doc-1/page-3.png"
    # No label: the service reads every box that has none, images and tables alike.
    assert input["bboxes"][0] == {"x": 0.1, "y": 0.2, "width": pytest.approx(0.5), "height": pytest.approx(0.3)}
    assert params == {"language": "French"}
    assert isinstance(job, VisionJob)


def test_a_vision_job_gives_one_description_per_region_by_its_id():
    output = {
        "s3_key": "k",
        "model": "qwen-vl",
        "results": [{"index": 0, "description": " Un histogramme. "}, {"index": 1, "description": "Les ventes."}],
        "failed": [],
    }
    job = VisionJob(FakeClient(output=output), SimpleNamespace(id="t-1"), "doc-1", 3, _to_describe())
    assert job.ready() and job.successful()
    page = PageDescriptions.model_validate(job.result)
    assert [(d.id, d.text) for d in page.descriptions] == [(2, "Un histogramme."), (5, "Les ventes.")]
    assert page.model_version == "qwen-vl" and page.usage.model == "qwen-vl"


def test_a_region_the_service_did_not_describe_is_absent():
    output = {
        "results": [{"index": 1, "description": "Les ventes."}, {"index": 0, "description": "  "}],
        "failed": [{"index": 0}],
    }
    job = VisionJob(FakeClient(output=output), SimpleNamespace(id="t-1"), "doc-1", 3, _to_describe())
    assert job.ready()
    assert [d["id"] for d in job.result["descriptions"]] == [5]


def test_a_vlm_task_that_failed_gives_an_error():
    job = VisionJob(
        FakeClient(status="failed", error="no model"), SimpleNamespace(id="t-1"), "doc-1", 3, _to_describe()
    )
    assert job.ready() and not job.successful() and job.result == "no model"
