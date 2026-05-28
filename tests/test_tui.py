import pytest
from unittest.mock import Mock, patch
from src.db.tui import (
    run, _print_menu, _read_int, _read_optional_int, 
    _print_records, _add_book, _show_all, _find_by_filter
)
from src.db.backend.errors import TableNotFoundError

@pytest.fixture
def mock_db():
    db = Mock()
    db.select_records.return_value = []
    return db

def test_print_menu(capsys):
    _print_menu()
    captured = capsys.readouterr()
    assert "Библиотека книг" in captured.out

@patch('builtins.input', side_effect=["abc", "5"])
def test_read_int_valid(mock_input):
    result = _read_int("Enter number: ")
    assert result == 5

@patch('builtins.input', side_effect=["42"])
def test_read_optional_int(mock_input):
    result = _read_optional_int("Enter: ")
    assert result == 42

@patch('builtins.input', side_effect=["", "exit"])
def test_read_optional_int_empty(mock_input):
    result = _read_optional_int("Enter: ")
    assert result is None

def test_print_records_empty(capsys):
    _print_records([])
    captured = capsys.readouterr()
    assert "Записи не найдены" in captured.out

def test_print_records_with_data(capsys):
    records = [
        {"book_id": 1, "title": "Book1", "author": "Author1", "year": 2020, "genre": "Fiction"}
    ]
    _print_records(records)
    captured = capsys.readouterr()
    assert "Book1" in captured.out

@patch('builtins.input', side_effect=["1", "Test Book", "Test Author", "2024", "Fantasy"])
def test_add_book(mock_input, mock_db):
    with patch('builtins.print'):
        _add_book(mock_db)
    assert mock_db.insert_record.called

def test_show_all(mock_db):
    with patch('builtins.print'):
        _show_all(mock_db)
    mock_db.select_records.assert_called_once_with("books")

def test_show_all_table_not_found(mock_db):
    mock_db.select_records.side_effect = TableNotFoundError("Table not found")
    with patch('builtins.print') as mock_print:
        _show_all(mock_db)
    mock_print.assert_called()

@patch('builtins.input', side_effect=["", "", "Orwell", "", ""])
def test_find_by_filter(mock_input, mock_db):
    with patch('builtins.print'):
        _find_by_filter(mock_db)
    mock_db.select_records.assert_called_once()

# Исправленные тесты - убираем декоратор patch для print
def test_run_with_memory_db():
    with patch('builtins.input', side_effect=["1", "0"]):
        with patch('src.db.tui.MemoryDatabase') as mock_db_class:
            mock_db = Mock()
            mock_db_class.return_value = mock_db
            with patch('builtins.print'):
                run()
            mock_db.create_table.assert_called()

def test_run_with_file_db():
    with patch('builtins.input', side_effect=["2", "0"]):
        with patch('src.db.tui.FileDatabase') as mock_db_class:
            mock_db = Mock()
            mock_db_class.return_value = mock_db
            with patch('builtins.print'):
                run()
            mock_db.create_table.assert_called()

def test_run_add_book():
    with patch('builtins.input', side_effect=["1", "1", "1", "Test", "Author", "2024", "Fiction", "0"]):
        with patch('src.db.tui.MemoryDatabase') as mock_db_class:
            mock_db = Mock()
            mock_db_class.return_value = mock_db
            with patch('builtins.print'):
                run()
            assert mock_db.insert_record.called

def test_run_search():
    with patch('builtins.input', side_effect=["1", "3", "", "", "Orwell", "", "", "0"]):
        with patch('src.db.tui.MemoryDatabase') as mock_db_class:
            mock_db = Mock()
            mock_db_class.return_value = mock_db
            mock_db.select_records.return_value = []
            with patch('builtins.print'):
                run()
            mock_db.select_records.assert_called()