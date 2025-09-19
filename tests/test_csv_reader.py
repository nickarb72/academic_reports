from typing import List, Dict, Any

import pytest
import csv
import tempfile
import os

from src.csv_reader import read_csv_files


def test_read_csv_files_valid(sample_csv_file: str, sample_student_data: List[Dict[str, Any]]):
    """Test reading valid CSV file."""
    result = read_csv_files([sample_csv_file])

    assert len(result) == 3
    assert all(isinstance(record, dict) for record in result)
    assert result[0]['student_name'] == 'Иванов Иван'
    assert result[0]['grade'] == 5.0


def test_read_csv_files_multiple(multiple_csv_files: List[str]):
    """Test reading multiple CSV files."""
    result = read_csv_files(multiple_csv_files)

    assert len(result) == 4


def test_read_csv_files_invalid_format(invalid_csv_file: str):
    """Test reading CSV file with invalid format."""
    with pytest.raises(ValueError, match="Invalid CSV format"):
        read_csv_files([invalid_csv_file])


def test_read_csv_files_missing_columns():
    """Test reading CSV file with missing columns."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        writer = csv.writer(f, delimiter=',')
        writer.writerow(['only', 'two', 'columns'])
        writer.writerow(['value1', 'value2'])
        temp_file = f.name

    try:
        with pytest.raises(ValueError, match="Invalid CSV format"):
            read_csv_files([temp_file])
    finally:
        os.unlink(temp_file)
