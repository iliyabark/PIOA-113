from .backend.file import FileDatabase
from .backend.memory import MemoryDatabase
from .backend.errors import TableAlreadyExistsError, TableNotFoundError, MissingColumnError


TABLE_NAME = "books"
COLUMNS = ("book_id", "title", "author", "year", "genre")


def _print_menu() -> None:
    print("\n=== Библиотека книг ===")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Найти по фильтру")
    print("0. Выход")


def _read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")


def _read_optional_int(prompt: str) -> int | None:
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None
        try:
            return int(raw)
        except ValueError:
            print("Ошибка: введите целое число или оставьте пустым.")


def _print_records(records: list[dict]) -> None:
    if not records:
        print("Записи не найдены.")
        return
    print(f"{'ID':<5} {'Название':<25} {'Автор':<20} {'Год':<6} {'Жанр'}")
    print("-" * 65)
    for r in records:
        print(f"{r['book_id']:<5} {r['title']:<25} {r['author']:<20} {r['year']:<6} {r['genre']}")


def _add_book(db) -> None:
    print("\nДобавление книги")
    book_id = _read_int("id: ")
    title = input("Название: ").strip()
    author = input("Автор: ").strip()
    year = _read_int("Год: ")
    genre = input("Жанр: ").strip()

    try:
        db.insert_record(TABLE_NAME, {
            "book_id": book_id,
            "title": title,
            "author": author,
            "year": year,
            "genre": genre,
        })
        print("Книга добавлена.")
    except Exception as e:
        print(f"Ошибка: {e}")


def _show_all(db) -> None:
    print("\nВсе книги:")
    try:
        _print_records(db.select_records(TABLE_NAME))
    except TableNotFoundError as e:
        print(f"Ошибка: {e}")


def _find_by_filter(db) -> None:
    print("\nПоиск (Enter = пропустить поле)")
    book_id = _read_optional_int("id: ")
    title = input("Название: ").strip() or None
    author = input("Автор: ").strip() or None
    year = _read_optional_int("Год: ")
    genre = input("Жанр: ").strip() or None

    filters = {}
    if book_id is not None:
        filters["book_id"] = book_id
    if title is not None:
        filters["title"] = title
    if author is not None:
        filters["author"] = author
    if year is not None:
        filters["year"] = year
    if genre is not None:
        filters["genre"] = genre

    try:
        _print_records(db.select_records(TABLE_NAME, **filters))
    except Exception as e:
        print(f"Ошибка: {e}")


def run() -> None:
    print("Выберите тип базы данных:")
    print("1. In-memory (данные не сохраняются)")
    print("2. File database (данные сохраняются в файл)")
    choice = input("Введите номер: ").strip()

    if choice == "2":
        db = FileDatabase()
    else:
        db = MemoryDatabase()

    try:
        db.create_table(TABLE_NAME, COLUMNS)
    except TableAlreadyExistsError:
        pass

    while True:
        _print_menu()
        action = input("Выберите действие: ").strip()

        if action == "1":
            _add_book(db)
        elif action == "2":
            _show_all(db)
        elif action == "3":
            _find_by_filter(db)
        elif action == "0":
            print("Выход.")
            break
        else:
            print("Неизвестная команда.")