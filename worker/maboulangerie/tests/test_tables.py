"""The tables of a page read by Maboulangerie's Tables service, as the table pod answered them."""

import pytest

from app import maboulangerie, tables, tasks
from app.config import settings
from app.contracts import Box, PageTables, Region, RegionType

BOX = Box(x_min=0.1, y_min=0.5, x_max=0.6, y_max=0.8)


def _region(order, type=RegionType.TABLE, box=BOX):
    return Region(type=type, score=0.9, reading_order=order, box=box)


def _cell(row, column, text, rowspan=1, colspan=1, bbox=None):
    return {"row": row, "column": column, "rowspan": rowspan, "colspan": colspan, "text": text, "bbox": bbox}


def _table(index, cells, rows=3, columns=2):
    return {"index": index, "row_count": rows, "column_count": columns, "cells": cells, "grid": [], "html": ""}


DATA = [
    _cell(0, 0, "Produit", bbox={"x": 0.1, "y": 0.5, "width": 0.25, "height": 0.1}),
    _cell(0, 1, "Total"),
    _cell(1, 0, "Baguette"),
    _cell(1, 1, "120"),
    _cell(2, 0, "Croissant"),
    _cell(2, 1, "80"),
]


class FakeClient:
    def __init__(self, output=None, error=None):
        self.output, self.error, self.calls = output, error, []

    def run(self, service, task, input, params=None, timeout=None, poll_interval=None):
        self.calls.append((service, task, input, params))
        if self.error:
            raise self.error
        return self.output


def test_only_the_table_regions_are_asked_in_reading_order_with_relative_boxes():
    asked = tables.bboxes_of([_region(3), _region(0, RegionType.TEXT), _region(1)])
    assert [region.reading_order for region, _ in asked] == [1, 3]
    bbox = asked[0][1]
    assert bbox["label"] == "table" and (bbox["x"], bbox["y"]) == (0.1, 0.5)
    assert bbox["width"] == pytest.approx(0.5) and bbox["height"] == pytest.approx(0.3)


def test_a_table_comes_back_with_its_cells_spans_and_header():
    page = tables.build_page_tables("doc-1", 2, [_region(4)], {"tables": [_table(0, DATA)], "failed": []})

    (table,) = page.tables
    assert (table.region_order, table.n_rows, table.n_cols) == (4, 3, 2)
    assert [(c.row, c.col, c.text) for c in table.cells][:2] == [(0, 0, "Produit"), (0, 1, "Total")]
    assert table.has_header is True and table.score == 1.0
    first = table.cells[0].box
    assert (first.x_min, first.x_max) == (0.1, pytest.approx(0.35))
    assert table.cells[1].box is None
    assert page.model_version == "maboulangerie-tables"


def test_a_first_row_of_numbers_is_not_a_header():
    cells = [_cell(0, 0, "2023"), _cell(0, 1, "12"), _cell(1, 0, "2024"), _cell(1, 1, "14")]
    page = tables.build_page_tables("d", 1, [_region(0)], {"tables": [_table(0, cells, rows=2)]})
    assert page.tables[0].has_header is False


def test_a_table_with_an_empty_row_is_kept_but_doubtful():
    cells = [_cell(0, 0, "a"), _cell(0, 1, "b"), _cell(1, 0, ""), _cell(1, 1, "")]
    page = tables.build_page_tables("d", 1, [_region(0)], {"tables": [_table(0, cells, rows=2)]})
    # Under the extraction worker's OCR_TABLE_MIN_SCORE (0.6).
    assert page.tables[0].score < 0.6


def test_a_span_past_the_table_is_cut_to_it():
    cells = [_cell(0, 0, "Total", colspan=5), _cell(1, 0, "a"), _cell(1, 1, "b")]
    page = tables.build_page_tables("d", 1, [_region(0)], {"tables": [_table(0, cells, rows=2)]})
    assert page.tables[0].cells[0].col_span == 2


def test_a_table_that_was_not_read_fails_there_is_no_fallback():
    with pytest.raises(ValueError, match=r"\[7\]"):
        tables.build_page_tables("d", 1, [_region(7)], {"tables": [], "failed": [0]})


def test_a_missing_table_in_the_answer_fails():
    with pytest.raises(ValueError):
        tables.build_page_tables("d", 1, [_region(0), _region(1)], {"tables": [_table(0, DATA)], "failed": []})


def test_the_task_sends_the_table_regions_to_the_tables_service(monkeypatch):
    client = FakeClient({"s3_key": "k", "tables": [_table(0, DATA)], "failed": []})
    monkeypatch.setattr(maboulangerie, "get_client", lambda: client)
    regions = [_region(0, RegionType.TEXT), _region(1)]

    result = tasks.table_regions.run(
        "doc-1", 3, "ocr-pages/doc-1/page-3.png", [r.model_dump(mode="json") for r in regions]
    )

    assert PageTables.model_validate(result).tables[0].region_order == 1
    ((service, task, input, params),) = client.calls
    assert (service, task) == ("Tables", "recognise")
    assert input["s3_key"] == "ocr-pages/doc-1/page-3.png" and [b["label"] for b in input["bboxes"]] == ["table"]
    assert params == {"padding": 10}


def test_an_error_of_maboulangerie_fails_the_task(monkeypatch):
    monkeypatch.setattr(maboulangerie, "get_client", lambda: FakeClient(error=ConnectionError("down")))
    with pytest.raises(ConnectionError):
        tasks.table_regions.run("d", 1, "k", [_region(0).model_dump(mode="json")])


def test_the_worker_consumes_the_table_queue_too():
    from app.celery_app import celery_app

    assert {q.name for q in celery_app.conf.task_queues} == {settings.LAYOUT_QUEUE_NAME, settings.TABLE_QUEUE_NAME}
    assert celery_app.conf.task_routes["app.tasks.table_regions"] == {"queue": "document_table"}
