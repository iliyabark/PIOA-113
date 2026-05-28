# PIOA-113
# Библиотека книг — In-Memory и File База Данных

# Библиотека книг — In-Memory и File База Данных

## Структура проекта

```
src/db/
├── backend/
│   ├── __init__.py
│   ├── database.py     # Абстрактный класс Database
│   ├── errors.py       # Пользовательские исключения
│   ├── file.py         # Файловая СУБД (JSON)
│   ├── memory.py       # In-memory СУБД
│   └── table.py        # Класс таблицы
├── __init__.py
├── __main__.py         # Точка входа
└── tui.py              # Консольный интерфейс

data/                   # Папка для JSON файлов таблиц

tests/
├── __init__.py
├── test_file_database.py  # Тесты файловой СУБД
└── test_memory.py         # Тесты in-memory СУБД
```

## Функциональность

- Два режима хранения: in-memory и файловый (JSON)
- Добавление книг (id, название, автор, год, жанр)
- Просмотр всех книг
- Поиск по любому полю
- Данные сохраняются между запусками (файловый режим)
- Обработка ошибок
- Автоматизированные тесты

## Запуск

```
python -m src.db
```

## Запуск тестов

```
python -m pytest tests/ -v
```

## Запуск тестов с покрытием

```
python -m pytest tests/ -v --cov=src --cov-report=term-missing
```