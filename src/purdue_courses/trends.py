import pandas as pd
import requests

def gpa_trends_table(response):
    """Return a table with the semester and GPA for each record."""
    records = response["data"]
    return pd.DataFrame.from_records(records, columns=["termName", "gpa"])


def get_gpa_trends(subject):
    """Fetch semester GPA trends for a Purdue subject."""
    reply = requests.get("https://boiler.tools/api/v1/trends", params={"subject": subject}, timeout=15)
    reply.raise_for_status()
    return gpa_trends_table(reply.json())