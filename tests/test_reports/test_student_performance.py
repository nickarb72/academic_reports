from typing import List

import pytest

from src.reports.student_performance import StudentPerformanceReport
from src.models import StudentRecord


def test_student_performance_report_generate(sample_student_data: List[StudentRecord]):
    """Test student performance report generation."""
    report = StudentPerformanceReport()
    headers, table_data = report.generate(sample_student_data)

    assert headers == ["", "student_name", "grade"]

    assert len(table_data) == 2
    assert all(len(row) == 3 for row in table_data)

    assert table_data[0][1] == 'Иванов Иван'
    assert table_data[0][2] == 5.0

    assert table_data[1][1] == 'Петров Петр'
    assert table_data[1][2] == 4.0


def test_student_performance_report_empty_data():
    """Test report with empty data."""
    report = StudentPerformanceReport()
    headers, table_data = report.generate([])

    assert headers == ["", "student_name", "grade"]
    assert table_data == []


def test_student_performance_report_single_student():
    """Test report with single student."""
    data = [
        {
            'student_name': 'Один Студент',
            'subject': 'Математика',
            'teacher_name': 'Учитель',
            'date': '2023-10-10',
            'grade': 4.5
        }
    ]

    report = StudentPerformanceReport()
    headers, table_data = report.generate(data)

    assert len(table_data) == 1
    assert table_data[0][1] == 'Один Студент'
    assert table_data[0][2] == 4.5


def test_student_performance_report_rounding():
    """Test grade rounding in report."""
    data = [
        {
            'student_name': 'Студент',
            'subject': 'Математика',
            'teacher_name': 'Учитель',
            'date': '2023-10-10',
            'grade': 4.0
        },
        {
            'student_name': 'Студент',
            'subject': 'Физика',
            'teacher_name': 'Учитель',
            'date': '2023-10-11',
            'grade': 5.0
        }
    ]

    report = StudentPerformanceReport()
    headers, table_data = report.generate(data)

    assert table_data[0][2] == 4.5
