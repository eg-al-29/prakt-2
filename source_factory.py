from source_contract import IRequestSource
from source_implementations import (
    DatabaseRequestSource,
    FileRequestSource,
    WebServiceRequestSource,
)


class RequestSourceFactory:
    """
    Фабричный метод выбора источника обращений по параметру конфигурации.
    Создаёт только объекты семейства «источник обращений».
    """

    _CREATORS = {
        "db": DatabaseRequestSource,
        "file": FileRequestSource,
        "web": WebServiceRequestSource,
    }

    @classmethod
    def create(cls, source_type: str) -> IRequestSource:
        creator = cls._CREATORS.get(source_type)
        if creator is None:
            allowed = ", ".join(cls._CREATORS)
            raise ValueError(
                f"Неизвестный тип источника: '{source_type}'. "
                f"Допустимые значения: {allowed}."
            )
        return creator()
