import pytest
from unittest.mock import MagicMock
from source_contract import IRequestSource
from domain import RequestHandler, RequestResult


class StubRequestSource(IRequestSource):
    """Тестовая заглушка источника обращений (без БД, файлов и сети)."""

    def __init__(self, has_duplicate: bool = False, saved_id: str = "test-id-001"):
        self._has_duplicate = has_duplicate
        self._saved_id = saved_id

    def is_duplicate(self, student_id: str, subject: str) -> bool:
        return self._has_duplicate

    def save(self, student_id: str, subject: str, body: str) -> str:
        return self._saved_id


# --- Тест 1: успешная обработка нового обращения ---
def test_handle_new_request_returns_id():
    source = StubRequestSource(has_duplicate=False, saved_id="abc-123")
    handler = RequestHandler(source)

    result = handler.handle("s01", "Тема А", "Текст")

    assert isinstance(result, RequestResult)
    assert result.request_id == "abc-123"


# --- Тест 2: успешная обработка — сообщение содержит идентификатор ---
def test_handle_new_request_message_contains_id():
    source = StubRequestSource(has_duplicate=False, saved_id="xyz-999")
    handler = RequestHandler(source)

    result = handler.handle("s02", "Тема Б", "Текст")

    assert "xyz-999" in result.message


# --- Тест 3: дубль — выбрасывается ValueError ---
def test_handle_duplicate_raises_value_error():
    source = StubRequestSource(has_duplicate=True)
    handler = RequestHandler(source)

    with pytest.raises(ValueError):
        handler.handle("s03", "Тема В", "Текст")


# --- Тест 4: дубль — save не вызывается ---
def test_handle_duplicate_does_not_save():
    source = MagicMock(spec=IRequestSource)
    source.is_duplicate.return_value = True
    handler = RequestHandler(source)

    with pytest.raises(ValueError):
        handler.handle("s04", "Тема Г", "Текст")

    source.save.assert_not_called()
