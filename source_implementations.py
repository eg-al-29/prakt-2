import uuid
from source_contract import IRequestSource


class DatabaseRequestSource(IRequestSource):
    """
    Учебная реализация источника на основе базы данных.
    Реальное подключение заменено имитацией; точки подключения отмечены.
    """

    def __init__(self):
        # Точка подключения: здесь был бы connection string / engine
        # self._conn = create_engine(DB_URL)
        self._store: dict[str, dict] = {}

    def is_duplicate(self, student_id: str, subject: str) -> bool:
        # Точка запроса: SELECT 1 FROM requests WHERE student_id=? AND subject=?
        return any(
            r["student_id"] == student_id and r["subject"] == subject
            for r in self._store.values()
        )

    def save(self, student_id: str, subject: str, body: str) -> str:
        # Точка записи: INSERT INTO requests ... RETURNING id
        rid = str(uuid.uuid4())
        self._store[rid] = {"student_id": student_id, "subject": subject, "body": body}
        return rid


class FileRequestSource(IRequestSource):
    """
    Учебная реализация источника на основе файла.
    Хранение в памяти имитирует чтение/запись файла.
    """

    def __init__(self):
        # Точка конфигурации: здесь был бы путь к файлу
        # self._path = Path(FILE_PATH)
        self._store: dict[str, dict] = {}

    def is_duplicate(self, student_id: str, subject: str) -> bool:
        # Точка чтения: with open(self._path) as f: data = json.load(f)
        return any(
            r["student_id"] == student_id and r["subject"] == subject
            for r in self._store.values()
        )

    def save(self, student_id: str, subject: str, body: str) -> str:
        # Точка записи: with open(self._path, 'w') as f: json.dump(data, f)
        rid = str(uuid.uuid4())
        self._store[rid] = {"student_id": student_id, "subject": subject, "body": body}
        return rid


class WebServiceRequestSource(IRequestSource):
    """
    Учебная реализация источника на основе веб-сервиса.
    Сетевые вызовы имитированы; точки HTTP-запросов отмечены.
    """

    def __init__(self):
        # Точка конфигурации: здесь был бы base_url и auth token
        # self._base_url = WEB_SERVICE_URL
        self._store: dict[str, dict] = {}

    def is_duplicate(self, student_id: str, subject: str) -> bool:
        # Точка запроса: GET /requests?student_id=...&subject=...
        return any(
            r["student_id"] == student_id and r["subject"] == subject
            for r in self._store.values()
        )

    def save(self, student_id: str, subject: str, body: str) -> str:
        # Точка запроса: POST /requests {"student_id": ..., "subject": ..., "body": ...}
        rid = str(uuid.uuid4())
        self._store[rid] = {"student_id": student_id, "subject": subject, "body": body}
        return rid
