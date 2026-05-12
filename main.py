import json
import sys
from pathlib import Path

from source_factory import RequestSourceFactory
from domain import RequestHandler


def load_config(path: str = "config.json") -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    config = load_config()
    source_type = config.get("dataSourceType", "db")
    source = RequestSourceFactory.create(source_type)
    handler = RequestHandler(source)

    try:
        result = handler.handle("student_42", "Сдача задолженности", "Прошу допустить к пересдаче.")
        print(result.message)
        # Попытка добавить дубль
        handler.handle("student_42", "Сдача задолженности", "Повторная попытка.")
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
