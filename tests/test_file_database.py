import tempfile
import unittest
from src.db.backend.errors import TableNotFoundError, TableAlreadyExistsError
from src.db.backend.file import FileDatabase


class TestFileDatabase(unittest.TestCase):

    def test_data_saved_between_instances(self):
        with tempfile.TemporaryDirectory() as directory:
            db1 = FileDatabase(directory)
            db1.create_table("books", ("book_id", "title"))
            db1.insert_record("books", {"book_id": 1, "title": "Книга1"})

            db2 = FileDatabase(directory)
            records = db2.select_records("books")
            self.assertEqual(records, [{"book_id": 1, "title": "Книга1"}])

    def test_select_with_filters(self):
        with tempfile.TemporaryDirectory() as directory:
            db = FileDatabase(directory)
            db.create_table("books", ("book_id", "title"))
            db.insert_record("books", {"book_id": 1, "title": "Книга1"})
            db.insert_record("books", {"book_id": 2, "title": "Книга2"})

            records = db.select_records("books", title="Книга2")
            self.assertEqual(records, [{"book_id": 2, "title": "Книга2"}])

    def test_select_from_missing_table(self):
        with tempfile.TemporaryDirectory() as directory:
            db = FileDatabase(directory)
            with self.assertRaises(TableNotFoundError):
                db.select_records("books")

    def test_table_already_exists(self):
        with tempfile.TemporaryDirectory() as directory:
            db = FileDatabase(directory)
            db.create_table("books", ("book_id", "title"))
            with self.assertRaises(TableAlreadyExistsError):
                db.create_table("books", ("book_id", "title"))

    def test_select_all_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            db = FileDatabase(directory)
            db.create_table("books", ("book_id", "title"))
            records = db.select_records("books")
            self.assertEqual(records, [])


if __name__ == "__main__":
    unittest.main()