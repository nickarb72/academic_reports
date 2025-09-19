from typing import Dict, Type

from src.reports.base import Report

AVAILABLE_REPORTS: Dict[str, Type[Report]] = {}


def register_report(name: str, report_class: Type[Report]) -> None:
    """Register a new report type.

    Args:
        name: Report identifier for CLI usage.
        report_class: Report class to register.
    """
    AVAILABLE_REPORTS[name] = report_class


def get_report(name: str) -> Type[Report]:
    """Get report class by name.

    Args:
        name: Report identifier.

    Returns:
        Report class.

    Raises:
        ValueError: If report not found.
    """
    if name not in AVAILABLE_REPORTS:
        raise ValueError(f"Unknown report type: {name}")
    return AVAILABLE_REPORTS[name]
