class DatabaseError(Exception):
    """Базовый класс для ошибок базы данных."""

class TableAlreadyExistsError(DatabaseError):
    """Таблица уже существует."""

class TableNotFoundError(DatabaseError):
    """Таблица не найдена."""

class MissingColumnError(DatabaseError):
    """Отсутствует обязательное поле."""

class UnknownColumnError(DatabaseError):
    """Неизвестное поле."""

class InvalidStorageDataError(DatabaseError):
    """Повреждённые данные в файле."""

    