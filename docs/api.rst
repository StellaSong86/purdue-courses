API reference
=============

Instructor lookup
-----------------

Start with a subject code such as ``CS`` to get instructor names and slugs.
Use a slug with :func:`purdue_courses.get_teaching_history` to look up that
instructor's courses and semesters.

.. autofunction:: purdue_courses.get_subject_instructors

GPA trends
----------

.. autofunction:: purdue_courses.get_gpa_trends

Course sections
---------------

Set ``open_only=True`` to see only sections with available seats.

.. autofunction:: purdue_courses.get_course_sections

Working with saved responses
----------------------------

.. autofunction:: purdue_courses.instructor_table

.. autofunction:: purdue_courses.gpa_trends_table

.. autofunction:: purdue_courses.sections_table

Handling rate limits
--------------------

.. autofunction:: purdue_courses.get_with_retry