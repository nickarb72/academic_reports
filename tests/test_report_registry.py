import pytest

from src.report_registry import register_report, get_report
from src.reports.base import Report
from src.reports.student_performance import StudentPerformanceReport


class MockReport(Report):
    """Mock report for testing."""

    def generate(self, data):
        return ["Header"], [["Data"]]


def test_register_and_get_report():
    """Test registering and getting a report."""
    register_report('test-report', MockReport)
    report_class = get_report('test-report')

    assert report_class == MockReport
    assert isinstance(report_class(), MockReport)


def test_register_lazy_report():
    """Test lazy registration and loading."""
    from src.reports import student_performance

    report_class = get_report('student-performance')

    assert report_class == StudentPerformanceReport
    assert isinstance(report_class(), StudentPerformanceReport)


def test_get_nonexistent_report():
    """Test getting non-existent report."""
    with pytest.raises(ValueError, match="Unknown report type"):
        get_report('nonexistent-report')
