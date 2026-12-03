"""The regions of a page, from Maboulangerie's boxes (app/layout.py)."""

import pytest

from app import layout
from app.config import settings
from app.contracts import PageLayout, RegionType


def item(x, y, width, height, label="text", score=0.9):
    return {"x": x, "y": y, "width": width, "height": height, "score": score, "label": label}


def regions(items, width=1000, height=1000):
    return layout.build_regions(items, width, height)


# --- reading order ---


def test_a_single_column_is_read_from_top_to_bottom():
    boxes = [(0.1, 0.5, 0.9, 0.6), (0.1, 0.1, 0.9, 0.2), (0.1, 0.3, 0.9, 0.4)]
    assert layout.reading_order(boxes) == [1, 2, 0]


def test_two_columns_are_read_one_after_the_other_not_row_by_row():
    left = [(0.05, 0.2, 0.45, 0.3), (0.05, 0.4, 0.45, 0.5)]
    right = [(0.55, 0.2, 0.95, 0.3), (0.55, 0.4, 0.95, 0.5)]
    # Listed in the order a row-by-row sort would give: left 1, right 1, left 2, right 2.
    boxes = [left[0], right[0], left[1], right[1]]
    assert layout.reading_order(boxes) == [0, 2, 1, 3]


def test_a_title_above_two_columns_comes_first_and_a_footer_last():
    title = (0.1, 0.05, 0.9, 0.12)
    left, right = (0.05, 0.2, 0.45, 0.8), (0.55, 0.2, 0.95, 0.8)
    footer = (0.1, 0.9, 0.9, 0.95)
    assert layout.reading_order([footer, right, left, title]) == [3, 2, 1, 0]


def test_boxes_that_overlap_are_still_all_ordered():
    boxes = [(0.1, 0.1, 0.6, 0.5), (0.4, 0.3, 0.9, 0.7), (0.2, 0.2, 0.8, 0.6)]
    assert sorted(layout.reading_order(boxes)) == [0, 1, 2]


def test_nothing_gives_nothing():
    assert layout.reading_order([]) == []


# --- the regions ---


def test_a_box_becomes_a_region_with_its_type_box_and_order():
    found = regions([item(0.1, 0.1, 0.8, 0.1, "doc_title"), item(0.1, 0.3, 0.8, 0.4, "text")])
    assert [(r.type, r.reading_order, r.title_level) for r in found] == [
        (RegionType.TITLE, 0, 1),
        (RegionType.TEXT, 1, None),
    ]
    assert (found[0].box.x_min, found[0].box.y_min, found[0].box.x_max, found[0].box.y_max) == pytest.approx(
        (0.1, 0.1, 0.9, 0.2)
    )


def test_a_section_title_has_level_two_and_an_unknown_label_is_other():
    found = regions([item(0.1, 0.1, 0.8, 0.1, "paragraph_title"), item(0.1, 0.3, 0.8, 0.1, "new_label")])
    assert [(r.type, r.title_level) for r in found] == [(RegionType.TITLE, 2), (RegionType.OTHER, None)]


def test_noise_is_dropped_by_score_and_by_size():
    found = regions(
        [
            item(0.1, 0.1, 0.8, 0.1, score=0.4),  # under OCR_REGION_MIN_SCORE
            item(0.1, 0.3, 0.8, 0.01),  # 10 px high, under OCR_REGION_MIN_PIXELS
            item(0.1, 0.5, 0.8, 0.1, score=0.6),
        ]
    )
    assert len(found) == 1 and found[0].score == pytest.approx(0.6)


def test_a_table_is_kept_from_a_lower_score():
    found = regions([item(0.1, 0.1, 0.8, 0.3, "table", score=0.35), item(0.1, 0.6, 0.8, 0.1, "text", score=0.35)])
    assert [r.type for r in found] == [RegionType.TABLE]


def test_of_two_regions_that_are_one_the_better_score_stays():
    found = regions([item(0.1, 0.1, 0.8, 0.2, score=0.7), item(0.11, 0.11, 0.78, 0.18, score=0.95)])
    assert len(found) == 1 and found[0].score == pytest.approx(0.95)


def test_the_count_is_capped_and_the_lowest_scores_go(monkeypatch):
    monkeypatch.setattr(settings, "OCR_MAX_REGIONS_PER_PAGE", 2)
    found = regions([item(0.1, 0.1 + 0.2 * n, 0.8, 0.1, score=s) for n, s in enumerate((0.6, 0.99, 0.8))])
    assert sorted(r.score for r in found) == pytest.approx([0.8, 0.99])


def test_a_box_that_goes_out_of_the_page_is_kept_inside_it():
    found = regions([item(0.5, 0.5, 0.9, 0.9)])
    assert found[0].box.x_max == 1.0 and found[0].box.y_max == 1.0


def test_a_page_without_region_is_a_valid_layout():
    page = layout.build_layout("doc-1", 2, [], 800, 1000)
    assert (page.document_id, page.page_number, page.regions) == ("doc-1", 2, [])
    assert PageLayout.model_validate(page.model_dump(mode="json")) == page


def test_the_layout_carries_the_size_of_the_image():
    page = layout.build_layout("doc-1", 1, [item(0.1, 0.1, 0.8, 0.1)], 1654, 2339)
    assert (page.width_px, page.height_px, page.model_version) == (1654, 2339, "maboulangerie-layout")
