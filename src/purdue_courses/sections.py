import pandas as pd
import requests

def sections_table(response, open_only=False):
    """Return course sections, optionally keeping only those with open seats."""
    sections = response["data"]["sections"]

    rows = []

    for current_section in sections:
        row = {
            "section_code": current_section["section"],
            "section_type": current_section["type"],
            "open_seats": current_section["seats"]["open"],
        }
        rows.append(row)

    table = pd.DataFrame.from_records(rows, columns=["section_code", "section_type", "open_seats"])

    if open_only:
        table = table.loc[table["open_seats"] > 0]

    return table



def get_course_sections(course_slug, term, open_only=False):
    """Fetch course sections for a term, optionally keeping only open sections."""
    url = f"https://boiler.tools/api/v1/courses/{course_slug}/sections"
    reply = requests.get(url, params={"term": term}, timeout=15)
    reply.raise_for_status()
    return sections_table(reply.json(), open_only=open_only)