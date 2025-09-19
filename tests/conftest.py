import pytest
import tempfile
import csv
import os
from typing import List, Dict, Any


@pytest.fixture
def sample_student_data() -> List[Dict[str, Any]]:
    """Sample student data for testing."""
    return [
        {
            'student_name': 'Иванов Иван',
            'subject': 'Математика',
            'teacher_name': 'Петрова Ольга',
            'date': '2023-10-10',
            'grade': 5.0
        },
        {
            'student_name': 'Петров Петр',
            'subject': 'Математика',
            'teacher_name': 'Петрова Ольга',
            'date': '2023-10-10',
            'grade': 4.0
        },
        {
            'student_name': 'Иванов Иван',
            'subject': 'Физика',
            'teacher_name': 'Сидоров Иван',
            'date': '2023-10-11',
            'grade': 5.0
        }
    ]


@pytest.fixture
def sample_csv_file(sample_student_data: List[Dict[str, Any]]) -> str:
    """Create temporary CSV file with sample data."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=sample_student_data[0].keys(), delimiter=',')
        writer.writeheader()
        writer.writerows(sample_student_data)

    yield f.name
    os.unlink(f.name)


@pytest.fixture
def multiple_csv_files(sample_student_data: List[Dict[str, Any]]) -> List[str]:
    """Create multiple temporary CSV files."""
    file_paths = []

    for i in range(2):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=sample_student_data[0].keys(), delimiter=',')
            writer.writeheader()
            file_data = [dict(record, grade=record['grade'] + i) for record in sample_student_data[:2]]
            writer.writerows(file_data)
            file_paths.append(f.name)

    yield file_paths

    for file_path in file_paths:
        os.unlink(file_path)


@pytest.fixture
def invalid_csv_file() -> str:
    """Create temporary CSV file with invalid data."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write("invalid,csv,data\n1,2,3\n")

    yield f.name
    os.unlink(f.name)
