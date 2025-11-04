# BLL - Business Logic Layer
from dataclasses import dataclass

@dataclass
class StudentDTO:
    """
    Data Transfer Object (DTO).
    Використовується на рівнях BLL та PL, щоб не мати залежності від DAL.entity.
    """
    last_name: str
    first_name: str
    course: int
    student_id: str
    scholarship: float
    passport_series: str
    passport_number: str

    def __str__(self):
        return (f"Студент: {self.last_name} {self.first_name}, "
                f"Курс: {self.course}, ID: {self.student_id}, "
                f"Стипендія: {self.scholarship} грн")