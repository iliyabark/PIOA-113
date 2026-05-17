from .errors import DuplicateIDError, InvalidAgeError

type BookRecord = tuple[int, str, str, int, str]


class BookTable:
    def __init__(self) -> None:
        self._books: list[BookRecord] = []

    def create_record(
        self,
        book_id: int,
        title: str,
        author: str,
        year: int,
        genre: str,
    ) -> BookRecord:
        """Добавляет новую книгу."""

        if year < 0:
            raise InvalidAgeError("Поле year не может быть отрицательным.")

        if any(record[0] == book_id for record in self._books):
            raise DuplicateIDError(f"Запись с id={book_id} уже существует.")

        new_record: BookRecord = (
            book_id,
            title.strip(),
            author.strip(),
            year,
            genre.strip(),
        )
        self._books.append(new_record)
        return new_record

    def select_record(
        self,
        book_id: int | None = None,
        title: str | None = None,
        author: str | None = None,
        year: int | None = None,
        genre: str | None = None,
    ) -> list[BookRecord]:
        """Возвращает записи по фильтрам."""

        if all(f is None for f in [book_id, title, author, year, genre]):
            return self._books.copy()

        result: list[BookRecord] = []

        for record in self._books:
            if book_id is not None and record[0] != book_id:
                continue
            if title is not None and record[1] != title:
                continue
            if author is not None and record[2] != author:
                continue
            if year is not None and record[3] != year:
                continue
            if genre is not None and record[4] != genre:
                continue
            result.append(record)

        return result