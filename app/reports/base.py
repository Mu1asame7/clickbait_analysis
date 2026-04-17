from abc import ABC, abstractmethod


class Report(ABC):
    """Базовый класс для отчетов"""

    @property
    @abstractmethod
    def name(self) -> str:
        """Название отчета"""
        pass

    @abstractmethod
    def filter(self, data: list[dict]) -> list[dict]:
        pass

    @abstractmethod
    def sort(self, data: list[dict]) -> list[dict]:
        """Сортировка данных"""
        pass

    @abstractmethod
    def columns(self) -> list[str]:
        """Колонки для вывода"""
        pass

    @abstractmethod
    def prepare_display(self, data: list[dict]) -> list[dict]:
        pass
