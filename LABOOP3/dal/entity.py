# DAL - Data Access Layer

class Student:
    def __init__(self, last_name: str, first_name: str, course: int,
                 student_id: str, scholarship: float,
                 passport_series: str, passport_number: str):
        self.last_name = last_name
        self.first_name = first_name
        self.course = course
        self.student_id = student_id
        self.scholarship = scholarship
        self.passport_series = passport_series
        self.passport_number = passport_number

    # Допоміжний метод для серіалізаторів
    def to_dict(self):
        return self.__dict__

    # Допоміжний метод для серіалізаторів
    @staticmethod
    def from_dict(data: dict):
        return Student(**data)