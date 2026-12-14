.. Purdue Instructor Teaching History documentation master file, created by
   sphinx-quickstart on Mon Dec 14 02:08:25 2026.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Purdue Instructor Teaching History documentation
================================================

Look up an instructor's teaching history
----------------------------------------

Use the instructor slug from ``get_subject_instructors`` to look up the
courses an instructor taught. The result is a table with three columns:
``course_code``, ``course_title``, and ``semester``.

For example, to see which semesters Jeffrey A. Turkstra taught CS 24000:

.. code-block:: python

   from purdue_courses import get_teaching_history

   history = get_teaching_history("turkstra-jeffrey-a")
   print(history.loc[history["course_code"] == "CS 24000"])

.. autofunction:: purdue_courses.get_teaching_history


.. toctree::
   :maxdepth: 2
   :caption: Contents:

   api