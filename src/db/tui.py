from .backend.memory import BookTable
from .backend.errors import InvalidAgeError, DuplicateIDError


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


def _print_records(records: list[tuple]) -> None:
    if not records:
        print("Записи не найдены.")
        return
    print(f"{'ID':<5} {'Название':<25} {'Автор':<20} {'Год':<6} {'Жанр'}")
    print("-" * 65)
    for r in records:
        print(f"{r[0]:<5} {r[1]:<25} {r[2]:<20} {r[3]:<6} {r[4]}")


def _add_book(table: BookTable) -> None:
    print("\nДобавление книги")
    book_id = _read_int("id: ")
    title = input("Название: ").strip()
    author = input("Автор: ").strip()
    year = _read_int("Год: ")
    genre = input("Жанр: ").strip()

    try:
        record = table.create_record(book_id, title, author, year, genre)
        print(f"Книга добавлена: {record}")
    except (InvalidAgeError, DuplicateIDError) as e:
        print(f"Ошибка: {e}")


def _show_all(table: BookTable) -> None:
    print("\nВсе книги:")
    _print_records(table.select_record())


def _find_by_filter(table: BookTable) -> None:
    print("\nПоиск (Enter = пропустить поле)")
    book_id = _read_optional_int("id: ")
    title = input("Название: ").strip() or None
    author = input("Автор: ").strip() or None
    year = _read_optional_int("Год: ")
    genre = input("Жанр: ").strip() or None

    records = table.select_record(
        book_id=book_id,
        title=title,
        author=author,
        year=year,
        genre=genre,
    )
    _print_records(records)


def run() -> None:
    """Запускает главный цикл интерфейса."""
    table = BookTable()

    while True:
        _print_menu()
        action = input("Выберите действие: ").strip()

        if action == "1":
            _add_book(table)
        elif action == "2":
            _show_all(table)
        elif action == "3":
            _find_by_filter(table)
        elif action == "0":
            print("Выход.")
            break
        else:
            print("Неизвестная команда.")