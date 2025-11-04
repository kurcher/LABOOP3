# BLL - Business Logic Layer
from typing import List
from dal.entity_context import EntityContext
from dal.entity import Student as DalStudent  # Імпортуємо DAL сутність з аліасом
from .student_dto import StudentDTO
from .custom_exceptions import (
    InvalidStudentDataException,
    StudentNotFoundException,
    DataContextException
)


class StudentService:
    """
    Клас сервісу, що реалізує всю бізнес-логіку.
    Не містить жодного print() або input().
    Працює ТІЛЬКИ з DTO і генерує власні винятки.
    """

    def __init__(self, context: EntityContext):
        self._context = context
        self._students: List[StudentDTO] = []  # Внутрішній кеш (in-memory)
        self._current_file: str = None

    # --- Приватні методи-маппери DTO <-> Entity ---

    def _map_to_entity(self, dto: StudentDTO) -> DalStudent:
        """Конвертує DTO в DAL Entity."""
        return DalStudent(**dto.__dict__)

    def _map_to_dto(self, entity: DalStudent) -> StudentDTO:
        """Конвертує DAL Entity в DTO."""
        return StudentDTO(**entity.__dict__)

    # --- Публічні методи для PL (Menu) ---

    def load_data(self, file_path: str):
        """Завантажує дані з файлу, оновлює кеш."""
        try:
            dal_students = self._context.load_students(file_path)
            self._students = [self._map_to_dto(s) for s in dal_students]
            self._current_file = file_path
        except Exception as e:
            # Перехоплюємо будь-яку помилку DAL і загортаємо у власну
            raise DataContextException(f"Помилка завантаження даних: {e}")

    def save_data(self, file_path: str = None):
        """Зберігає поточний кеш у файл."""
        path = file_path or self._current_file
        if not path:
            raise DataContextException("Не вказано файл для збереження.")

        try:
            dal_students = [self._map_to_entity(dto) for dto in self._students]
            self._context.save_students(path, dal_students)
        except Exception as e:
            raise DataContextException(f"Помилка збереження даних: {e}")

    def get_all_students(self) -> List[StudentDTO]:
        """Повертає всіх студентів з кешу."""
        return self._students

    def add_student(self, student_dto: StudentDTO):
        """Додає нового студента (з валідацією)."""
        if not student_dto.last_name or not student_dto.first_name:
            raise InvalidStudentDataException("Ім'я та прізвище не можуть бути порожніми.")
        if not (1 <= student_dto.course <= 6):
            raise InvalidStudentDataException("Курс має бути в діапазоні 1-6.")
        if any(s.student_id == student_dto.student_id for s in self._students):
            raise InvalidStudentDataException("Студент з таким ID вже існує.")

        self._students.append(student_dto)

    def delete_student(self, student_id: str):
        """Видаляє студента за ID."""
        student_to_delete = None
        for student in self._students:
            if student.student_id == student_id:
                student_to_delete = student
                break

        if student_to_delete:
            self._students.remove(student_to_delete)
        else:
            raise StudentNotFoundException(f"Студент з ID {student_id} не знайдений.")

    # --- МЕТОД ЗА ВАРІАНТОМ 14 ---

    def get_4th_year_no_scholarship(self) -> List[StudentDTO]:
        """
        Завдання варіанту 14:
        Обчислити кількість (та отримати) студентів 4-го курсу,
        які не отримують стипендії.
        """
        result = [
            student for student in self._students
            if student.course == 4 and student.scholarship == 0.0
        ]
        return result