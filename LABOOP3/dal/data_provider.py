# DAL - Data Access Layer
from abc import ABC, abstractmethod
from typing import List
from .entity import Student


class DataProvider(ABC):
    """
    Абстрактний базовий клас (інтерфейс) для роботи з даними.
    Виконує вимогу про абстракцію для роботи з файлами.
    """

    @abstractmethod
    def save(self, file_path: str, data: List[Student]):
        """Зберігає список студентів у файл."""
        pass

    @abstractmethod
    def load(self, file_path: str) -> List[Student]:
        """Завантажує список студентів з файлу."""
        pass