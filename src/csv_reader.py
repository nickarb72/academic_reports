import csv
from typing import List

from src.models import StudentRecord


def read_csv_files(file_paths: List[str]) -> List[StudentRecord]:
    """Read and combine data from multiple CSV files.

    Args:
        file_paths: List of paths to CSV files.

    Returns:
        Combined list of student records from all files.

    Raises:
        ValueError: If CSV parsing fails.
    """
    all_data: List[StudentRecord] = []

    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=',')
                for row in reader:
                    record: StudentRecord = {
                        'student_name': row['student_name'],
                        'subject': row['subject'],
                        'teacher_name': row['teacher_name'],
                        'date': row['date'],
                        'grade': float(row['grade'])
                    }
                    all_data.append(record)

        except (KeyError, ValueError) as e:
            raise ValueError(f"Invalid CSV format in {file_path}: {e}")
        except Exception as e:
            raise ValueError(f"Error reading {file_path}: {e}")

    return all_data
