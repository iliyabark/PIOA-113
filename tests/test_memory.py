import unittest
from src.db.backend.memory import BookTable
from src.db.backend.errors import InvalidAgeError, DuplicateIDError


class TestMemory(unittest.TestCase):

    def setUp(self):
        self.table = BookTable()

    def test_table_allocation(self):
        self.assertIsInstance(self.table, BookTable)

    def test_create_record(self):
        cases = [
            (1, "Война и мир", "Толстой", 1869, "Роман"),
            (2, "Мастер и Маргарита", "Булгаков", 1967, "Фантастика"),
            (3, "Преступление и наказание", "Достоевский", 1866, "Роман"),
        ]
        for test_data in cases:
            with self.subTest(test_data=test_data):
                record = self.table.create_record(*test_data)
                self.assertEqual(record, test_data)

    def test_create_record_negative_year(self):
        with self.assertRaises(InvalidAgeError) as context:
            self.table.create_record(1, "Книга", "Автор", -1, "Жанр")
        self.assertEqual(str(context.exception), "Поле year не может быть отрицательным.")

    def test_create_record_duplicate_id(self):
        self.table.create_record(1, "Книга", "Автор", 2000, "Жанр")
        with self.assertRaises(DuplicateIDError) as context:
            self.table.create_record(1, "Другая", "Автор2", 2001, "Жанр")
        self.assertEqual(str(context.exception), "Запись с id=1 уже существует.")

    def test_select_all(self):
        data = [
            (1, "Книга1", "Автор1", 2000, "Жанр1"),
            (2, "Книга2", "Автор2", 2001, "Жанр2"),
        ]
        for d in data:
            self.table.create_record(*d)
        self.assertEqual(self.table.select_record(), data)

    def test_select_by_id(self):
        self.table.create_record(1, "Книга1", "Автор1", 2000, "Жанр1")
        self.table.create_record(2, "Книга2", "Автор2", 2001, "Жанр2")
        result = self.table.select_record(book_id=1)
        self.assertEqual(result, [(1, "Книга1", "Автор1", 2000, "Жанр1")])

    def test_select_by_title(self):
        self.table.create_record(1, "Книга1", "Автор1", 2000, "Жанр1")
        self.table.create_record(2, "Книга2", "Автор2", 2001, "Жанр2")
        result = self.table.select_record(title="Книга1")
        self.assertEqual(result, [(1, "Книга1", "Автор1", 2000, "Жанр1")])

    def test_select_by_genre(self):
        self.table.create_record(1, "Книга1", "Автор1", 2000, "Роман")
        self.table.create_record(2, "Книга2", "Автор2", 2001, "Роман")
        self.table.create_record(3, "Книга3", "Автор3", 2002, "Фантастика")
        result = self.table.select_record(genre="Роман")
        self.assertEqual(len(result), 2)

    def test_select_no_results(self):
        self.table.create_record(1, "Книга1", "Автор1", 2000, "Жанр1")
        result = self.table.select_record(title="Несуществующая")
        self.assertEqual(result, [])