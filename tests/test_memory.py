import unittest
from src.db.backend.memory import MemoryDatabase
from src.db.backend.errors import (
    TableNotFoundError,
    TableAlreadyExistsError,
    MissingColumnError,
    UnknownColumnError,
)
from src.db.backend.table import Table


class TestMemoryDatabase(unittest.TestCase):

    def setUp(self):
        self.db = MemoryDatabase()
        self.db.create_table("books", ("book_id", "title", "author", "year", "genre"))

    def test_insert_and_select(self):
        self.db.insert_record("books", {"book_id": 1, "title": "Книга1", "author": "Автор1", "year": 2000, "genre": "Жанр1"})
        records = self.db.select_records("books")
        self.assertEqual(len(records), 1)

    def test_select_with_filter(self):
        self.db.insert_record("books", {"book_id": 1, "title": "Книга1", "author": "Автор1", "year": 2000, "genre": "Жанр1"})
        self.db.insert_record("books", {"book_id": 2, "title": "Книга2", "author": "Автор2", "year": 2001, "genre": "Жанр2"})
        records = self.db.select_records("books", title="Книга1")
        self.assertEqual(records, [{"book_id": 1, "title": "Книга1", "author": "Автор1", "year": 2000, "genre": "Жанр1"}])

    def test_table_not_found(self):
        with self.assertRaises(TableNotFoundError):
            self.db.select_records("nonexistent")

    def test_table_already_exists(self):
        with self.assertRaises(TableAlreadyExistsError):
            self.db.create_table("books", ("book_id", "title"))

    def test_select_empty(self):
        records = self.db.select_records("books")
        self.assertEqual(records, [])

    def test_select_multiple_filters(self):
        self.db.insert_record("books", {"book_id": 1, "title": "Книга1", "author": "Автор1", "year": 2000, "genre": "Роман"})
        self.db.insert_record("books", {"book_id": 2, "title": "Книга2", "author": "Автор1", "year": 2001, "genre": "Роман"})
        records = self.db.select_records("books", author="Автор1", genre="Роман")
        self.assertEqual(len(records), 2)


class TestTable(unittest.TestCase):

    def test_missing_column(self):
        table = Table(("book_id", "title"))
        with self.assertRaises(MissingColumnError):
            table.insert_record({"book_id": 1})

    def test_unknown_column(self):
        table = Table(("book_id", "title"))
        with self.assertRaises(UnknownColumnError):
            table.insert_record({"book_id": 1, "title": "Книга", "unknown": "поле"})

    def test_unknown_filter(self):
        table = Table(("book_id", "title"))
        with self.assertRaises(UnknownColumnError):
            table.select_records(unknown="value")

    def test_select_with_records(self):
        table = Table(("book_id", "title"), [{"book_id": 1, "title": "Книга1"}])
        records = table.select_records()
        self.assertEqual(records, [{"book_id": 1, "title": "Книга1"}])


if __name__ == "__main__":
    unittest.main()