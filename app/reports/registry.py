from typing import Dict, Type
from app.reports.base import Report


class ReportRegistry:
    """Регистр всех доступных отчётов"""
    
    _reports: Dict[str, Type[Report]] = {}
    
    @classmethod
    def register(cls, name: str, report_class: Type[Report]) -> None:
        """Зарегистрировать новый отчёт"""
        cls._reports[name] = report_class
    
    @classmethod
    def get(cls, name: str) -> Type[Report]:
        """Получить класс отчёта по имени"""
        if name not in cls._reports:
            available = ", ".join(cls._reports.keys())
            raise ValueError(f"Неизвестный отчёт: {name}. Доступны: {available}")
        return cls._reports[name]
    
    @classmethod
    def get_all(cls) -> Dict[str, Type[Report]]:
        """Получить все зарегистрированные отчёты"""
        return cls._reports.copy()