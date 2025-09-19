from typing import List, Tuple, Any, Dict
from collections import defaultdict

from src.models import StudentRecord
from src.report_registry import register_report
from src.reports.base import Report


class StudentPerformanceReport(Report):
    """Generates student performance report with average grades."""

    def generate(self, data: List[StudentRecord]) -> Tuple[List[str], List[List[Any]]]:
        """Generate student performance report.

        Args:
            data: List of student records.

        Returns:
            Headers and table data for student performance report.
        """
        student_grades: Dict[str, List[float]] = defaultdict(list)

        for record in data:
            student_grades[record['student_name']].append(record['grade'])

        results = []
        for student, grades in student_grades.items():
            avg_grade = sum(grades) / len(grades)
            results.append((student, round(avg_grade, 1)))

        results.sort(key=lambda x: (-x[1], x[0]))

        headers = ["", "student_name", "grade"]
        table_data = []

        for rank, (student, avg_grade) in enumerate(results, 1):
            table_data.append([rank, student, avg_grade])

        return headers, table_data


register_report('student-performance', StudentPerformanceReport)
