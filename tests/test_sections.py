import json
from pathlib import Path

from purdue_courses import sections_table


def test_open_section_filter():
    fixture = Path(__file__).parent / "fixtures" / "cs_24000_spring_2027_sections.json"
    response = json.loads(fixture.read_text(encoding="utf-8"))

    all_sections = sections_table(response)
    open_sections = sections_table(response, open_only=True)

    assert len(all_sections) == 33
    assert len(open_sections) == 23
    assert (open_sections["open_seats"] > 0).all()