# DAL - Data Access Layer
import csv
from typing import List
from .entity import Student
from .data_provider import DataProvider


class CsvProvider(DataProvider):
    """Реалізація "користувацької" серіалізації (у форматі CSV)."""

    # Визначаємо заголовки
    HEADERS = ['last_name', 'first_name', 'course', 'student_id',
               'scholarship', 'passport_series', 'passport_number']

    def save(self, file_path: str, data: List[Student]):
        with open(file_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(self.HEADERS)
            for student in data:
                writer.writerow([
                    student.last_name, student.first_name, student.course,
                    student.student_id, student.scholarship,
                    student.passport_series, student.passport_number
                ])

    def load(self, file_path: str) -> List[Student]:
        students = []
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # Пропускаємо рядок заголовків
            for row in reader:
                students.append(Student(
                    last_name=row[0],
                    first_name=row[1],
                    course=int(row[2]),
                    student_id=row[3],
                    scholarship=float(row[4]),
                    passport_series=row[5],
                    passport_number=row[6]
                ))
        return students