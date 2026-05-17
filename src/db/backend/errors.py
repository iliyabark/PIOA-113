class StudentTableError(Exception):
    """Базовый класс для ошибок таблицы."""
    pass

class InvalidAgeError(StudentTableError):
    """Некорректный возраст."""
    pass

class DuplicateIDError(StudentTableError):
    """Дублирующийся идентификатор."""
    pass