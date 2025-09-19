import pytest
import tempfile
import os

from unittest.mock import patch, MagicMock

from src.cli import parse_args, validate_files, main


def test_parse_args_valid():
    """Test parsing valid arguments."""
    test_args = ['--files', 'file1.csv', 'file2.csv', '--report', 'student-performance']

    with patch('sys.argv', ['cli.py'] + test_args):
        args = parse_args()

        assert args.files == ['file1.csv', 'file2.csv']
        assert args.report == 'student-performance'


def test_parse_args_missing_required():
    """Test parsing with missing required arguments."""
    with patch('sys.argv', ['cli.py']), pytest.raises(SystemExit):
        parse_args()


def test_validate_files_existing(sample_csv_file: str):
    """Test validating existing files."""
    validate_files([sample_csv_file])


def test_validate_files_nonexistent():
    """Test validating non-existent files."""
    with pytest.raises(FileNotFoundError):
        validate_files(['nonexistent.csv'])


def test_validate_files_mixed(sample_csv_file: str):
    """Test validating mix of existing and non-existent files."""
    with pytest.raises(FileNotFoundError):
        validate_files([sample_csv_file, 'nonexistent.csv'])


@patch('src.cli.validate_files')
@patch('src.cli.read_csv_files')
@patch('src.cli.get_report')
@patch('src.cli.tabulate')
def test_main_success(mock_tabulate, mock_get_report, mock_read_csv_files, mock_validate_files, sample_student_data):
    """Test successful main execution."""
    mock_validate_files.return_value = None
    mock_read_csv_files.return_value = sample_student_data
    mock_report_instance = MagicMock()
    mock_report_instance.generate.return_value = (['Header'], [['Data']])
    mock_report_class = MagicMock(return_value=mock_report_instance)
    mock_get_report.return_value = mock_report_class
    mock_tabulate.return_value = "table output"

    with patch('sys.argv', ['cli.py', '--files', 'test.csv', '--report', 'student-performance']), \
         patch('src.cli.print') as mock_print:

        main()

        mock_validate_files.assert_called_once_with(['test.csv'])
        mock_read_csv_files.assert_called_once_with(['test.csv'])
        mock_get_report.assert_called_once_with('student-performance')
        mock_report_instance.generate.assert_called_once_with(sample_student_data)
        mock_tabulate.assert_called_once()
        mock_print.assert_called_once()


@patch('src.cli.read_csv_files')
def test_main_value_error(mock_read_csv_files):
    """Test main with value error."""
    mock_read_csv_files.side_effect = ValueError("Invalid CSV")

    with patch('sys.argv', ['cli.py', '--files', 'test.csv', '--report', 'student-performance']), \
         patch('sys.exit') as mock_exit:

        main()
        mock_exit.assert_called_once_with(1)


@patch('src.cli.validate_files')
@patch('src.cli.read_csv_files')
def test_main_unexpected_error(mock_read_csv_files, mock_validate_files):
    """Test main with unexpected error."""
    mock_validate_files.return_value = None
    mock_read_csv_files.side_effect = RuntimeError("Unexpected error")

    with patch('sys.argv', ['cli.py', '--files', 'test.csv', '--report', 'student-performance']), \
         patch('sys.exit') as mock_exit:

        main()
        mock_exit.assert_called_once_with(2)


def test_main_file_not_found():
    """Test main with file not found error."""
    with patch('sys.argv', ['cli.py', '--files', 'nonexistent.csv', '--report', 'student-performance']), \
            patch('sys.exit') as mock_exit:

        main()
        mock_exit.assert_called_once_with(1)
