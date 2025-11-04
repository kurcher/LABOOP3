# BLL - Business Logic Layer

class StudentServiceException(Exception):
    """Базовий клас для винятків сервісу."""
    pass

class InvalidStudentDataException(StudentServiceException):
    """Виняток для некоректних даних студента."""
    pass

class StudentNotFoundException(StudentServiceException):
    """Виняток, якщо студент не знайдений."""
    pass

class DataContextException(StudentServiceException):
    """Виняток для помилок збереження/завантаження."""
    pass