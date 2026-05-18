import unittest
from src.db.backend.memory import MemoryDatabase
from src.db.backend.errors import TableNotFoundError, TableAlreadyExistsError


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