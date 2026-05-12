from abc import ABC, abstractmethod


class IRequestSource(ABC):
    """Контракт источника обращений."""

    @abstractmethod
    def is_duplicate(self, student_id: str, subject: str) -> bool:
        """Проверить, существует ли уже обращение от студента с таким темой."""

    @abstractmethod
    def save(self, student_id: str, subject: str, body: str) -> str:
        """Сохранить обращение, вернуть присвоенный идентификатор."""
