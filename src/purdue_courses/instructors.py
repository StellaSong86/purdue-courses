import pandas as pd
import requests

from .client import get_with_retry

def instructor_table(course_instructor_lists):
    """Combine course instructor lists and return one row per instructor slug."""
    records = []
    for instructor_list in course_instructor_lists:
        records.extend(instructor_list)

    table = pd.DataFrame.from_records(records, columns=["name", "slug"])
    return table.drop_duplicates(subset=["slug"], ignore_index=True)


def get_subject_instructors(subject):
    """List instructors who have taught courses in a Purdue subject."""
    base_url = "https://boiler.tools/api/v1"
    subject_code = subject.strip().upper()
    course_instructor_lists = []

    with requests.Session() as session:
        reply = get_with_retry(session, f"{base_url}/subjects/{subject_code}")
        courses = reply.json()["data"]["courses"]

        for course in courses:
            course_slug = course["slug"]
            url = f"{base_url}/courses/{course_slug}/instructors"
            reply = get_with_retry(session, url)
            instructors = reply.json()["data"]["instructors"]
            course_instructor_lists.append(instructors)

    return instructor_table(course_instructor_lists)


def get_teaching_history(instructor_slug, page_size=100):
    """Return the courses and semesters associated with an instructor."""
    url = "https://boiler.tools/api/v1/courses"
    columns = ["course_code", "course_title", "semester"]
    rows = []
    page = 1

    with requests.Session() as session:
        while True:
            params = {
                "q": f"prof:{instructor_slug}",
                "sort": "term",
                "dir": "desc",
                "limit": page_size,
                "page": page,
            }
            reply = get_with_retry(session, url, params=params)
            payload = reply.json()
            page_records = payload["data"]
            total = payload["meta"]["total"]

            for record in page_records:
                rows.append({
                    "course_code": f"{record['subject']} {record['number']}",
                    "course_title": record["title"],
                    "semester": record["termName"],
                })

            if len(rows) >= total:
                break
            if not page_records:
                raise RuntimeError("The API returned an empty page before the search was complete.")

            page += 1

    return pd.DataFrame.from_records(rows, columns=columns)