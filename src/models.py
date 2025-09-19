from typing import TypedDict


class StudentRecord(TypedDict):
    """Data model for a single student record."""
    student_name: str
    subject: str
    teacher_name: str
    date: str
    grade: float
