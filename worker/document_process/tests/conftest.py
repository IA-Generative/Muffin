import pytest


@pytest.fixture(autouse=True)
def _no_page_is_sent_to_maboulangerie(monkeypatch):
    """The extraction tasks hand the scanned pages of a file to Maboulangerie, which no test of theirs should reach: the
    parsed pages are given back as they are. A test of the reading itself sets its own (or calls app.ocr.scanned)."""
    monkeypatch.setattr("app.tasks._shared.read_scanned_pages", lambda document_id, data, result, reader=None: result)
