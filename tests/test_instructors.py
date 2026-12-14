import json
from pathlib import Path

from purdue_courses import instructor_table
from unittest.mock import Mock, patch
from purdue_courses import get_teaching_history


def test_instructor_table_deduplicates_by_slug():
    fixtures = Path(__file__).parent / "fixtures"
    cs240 = json.loads((fixtures / "cs_24000_instructors.json").read_text(encoding="utf-8"))
    cs307 = json.loads((fixtures / "cs_30700_instructors.json").read_text(encoding="utf-8"))

    first = cs240["data"]["instructors"]
    second = cs307["data"]["instructors"]
    result = instructor_table([first, second])

    assert len(first) + len(second) == 17
    assert len(result) == 14
    assert result["slug"].is_unique
    assert (result["slug"] == "turkstra-jeffrey-a").sum() == 1


def test_teaching_history_keeps_semesters_across_pages():
    fixtures = Path(__file__).parent / "fixtures"
    replies = []

    for page in (1, 2):
        path = fixtures / f"turkstra_history_page_{page}.json"
        saved = json.loads(path.read_text(encoding="utf-8"))

        # Use the four saved records as a complete two-page test case.
        saved["meta"]["total"] = 4
        reply = Mock()
        reply.json.return_value = saved
        replies.append(reply)

    with patch("purdue_courses.instructors.get_with_retry", side_effect=replies) as fetch:
        history = get_teaching_history("turkstra-jeffrey-a", page_size=2)

    requested_pages = [call.kwargs["params"]["page"] for call in fetch.call_args_list]
    assert requested_pages == [1, 2]
    assert len(history) == 4

    semesters = history.loc[history["course_code"] == "CS 24000", "semester"]
    assert set(semesters) == {"Spring 2026", "Spring 2025"}