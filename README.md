# Purdue Instructor Teaching History

`purdue-courses` is a Python client for the [boiler.tools API](https://boiler.tools/docs/). It helps students find instructors who have taught courses in a Purdue subject and look up which courses each instructor taught in each semester. Students can also explore semester GPA trends and find course sections with open seats. The API does not require a key.

## Project links

- [Documentation on Read the Docs](https://purdue-courses.readthedocs.io/en/latest/)
- [Version 0.1.0 on TestPyPI](https://test.pypi.org/project/purdue-courses/0.1.0/)

## Install from source

From the directory containing `pyproject.toml`, run:

```bash
uv sync
```

## Example: look up an instructor's teaching history

Start Python in the project environment with `uv run python`, then run:

```python
from purdue_courses import get_teaching_history

history = get_teaching_history("turkstra-jeffrey-a")
print(history.loc[history["course_code"] == "CS 24000"])
```

Each row shows a course code, course title, and semester. If an instructor taught the same course in several semesters, the table keeps a row for each one.

## Data sources

Course and instructor records come from [boiler.tools](https://boiler.tools/).
Its historical grade data comes from [boiler-grades](https://github.com/eduxstad/boiler-grades).