from abc import ABC, abstractmethod
from typing import List, Tuple, Any

from src.models import StudentRecord


class Report(ABC):
    """Abstract base class for all academic reports."""

    @abstractmethod
    def generate(self, data: List[StudentRecord]) -> Tuple[List[str], List[List[Any]]]:
        """Generate report from student data.

        Args:
            data: List of student records to process.

        Returns:
            Tuple of (headers, table_data) for tabulate.
        """
        pass
