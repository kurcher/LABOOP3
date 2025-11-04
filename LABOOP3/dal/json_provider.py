# DAL - Data Access Layer
import json
from typing import List
from .entity import Student
from .data_provider import DataProvider

class JsonProvider(DataProvider):
    """Реалізація JSON серіалізації."""

    def save(self, file_path: str, data: List[Student]):
        # Конвертуємо список об'єктів Student у список словників
        data_as_dicts = [student.to_dict() for student in data]
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data_as_dicts, f, indent=4, ensure_ascii=False)

    def load(self, file_path: str) -> List[Student]:
        with open(file_path, 'r', encoding='utf-8') as f:
            data_as_dicts = json.load(f)
        # Конвертуємо список словників назад у список об'єктів Student
        return [Student.from_dict(data_dict) for data_dict in data_as_dicts]