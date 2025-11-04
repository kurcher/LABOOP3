# DAL - Data Access Layer
import pickle
from typing import List
from .entity import Student
from .data_provider import DataProvider


class PickleProvider(DataProvider):
    """Реалізація бінарної серіалізації (Pickle)."""

    def save(self, file_path: str, data: List[Student]):
        with open(file_path, 'wb') as f:
            pickle.dump(data, f)

    def load(self, file_path: str) -> List[Student]:
        with open(file_path, 'rb') as f:
            return pickle.load(f)