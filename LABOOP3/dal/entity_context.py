# DAL - Data Access Layer
from typing import List
from .entity import Student
from .data_provider import DataProvider


class EntityContext:
    """
    Клас Context, що відповідає за фізичну роботу з даними.
    Він делегує конкретну реалізацію збереження/завантаження
    обраному DataProvider.
    """

    def __init__(self, provider: DataProvider):
        self._provider = provider

    def load_students(self, file_path: str) -> List[Student]:
        """Завантажити студентів з файлу через провайдер."""
        try:
            return self._provider.load(file_path)
        except FileNotFoundError:
            # Якщо файлу немає, повертаємо порожній список
            return []
        except Exception as e:
            print(f"[EntityContext Error] Помилка завантаження: {e}")
            return []

    def save_students(self, file_path: str, students: List[Student]):
        """Зберегти студентів у файл через провайдер."""
        try:
            self._provider.save(file_path, students)
        except Exception as e:
            print(f"[EntityContext Error] Помилка збереження: {e}")