import argparse
import os
import sys
from typing import List

from tabulate import tabulate

from src.csv_reader import read_csv_files
from src.report_registry import get_report


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate academic reports from CSV files."
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with student data"
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Type of report to generate"
    )

    return parser.parse_args()


def validate_files(file_paths: List[str]) -> None:
    """Validate that all files exist."""
    for file_path in file_paths:
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")


def main() -> None:
    """Main function to run the report generation."""
    try:
        args = parse_args()
        validate_files(args.files)

        from src.reports import student_performance  # noqa: F401

        data = read_csv_files(args.files)
        report_class = get_report(args.report)
        report = report_class()
        headers, table_data = report.generate(data)

        print(tabulate(table_data, headers=headers, tablefmt="grid"))

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(2)
