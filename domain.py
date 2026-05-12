from dataclasses import dataclass
from source_contract import IRequestSource


@dataclass
class RequestResult:
    request_id: str
    message: str


class RequestHandler:
    """
    Доменная логика обработки обращения студента.
    Зависит только от контракта IRequestSource, конкретные реализации неизвестны.
    """

    def __init__(self, source: IRequestSource):
        self._source = source

    def handle(self, student_id: str, subject: str, body: str) -> RequestResult:
        if self._source.is_duplicate(student_id, subject):
            raise ValueError(
                f"Обращение от студента '{student_id}' с темой '{subject}' уже существует."
            )
        request_id = self._source.save(student_id, subject, body)
        return RequestResult(
            request_id=request_id,
            message=f"Обращение принято, идентификатор: {request_id}",
        )
