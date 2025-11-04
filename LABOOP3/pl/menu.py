# PL - Presentation Layer
from bll.entity_service import StudentService
from bll.student_dto import StudentDTO
from bll.custom_exceptions import StudentServiceException  # Базовий виняток


class Menu:
    """
    Клас Menu, відповідає за всю взаємодію з користувачем.
    Використовує (залежить від) StudentService.
    Містить всі print() та input().
    Перехоплює винятки від BLL.
    """

    def __init__(self, service: StudentService):
        self._service = service

    def main_menu(self):
        """Головне меню програми."""
        print("\n--- СИСТЕМА УПРАВЛІННЯ СТУДЕНТАМИ ---")

        # На старті завантажуємо дані
        self._prompt_load()

        while True:
            print("\n[--- Головне Меню ---]")
            print("1. Показати всіх студентів")
            print("2. Додати нового студента")
            print("3. Видалити студента")
            print("4. [Завдання] Студенти 4-го курсу без стипендії")
            print("5. Зберегти дані у файл")
            print("6. Завантажити дані з файлу")
            print("0. Вихід")

            choice = input("Ваш вибір: ")

            try:
                if choice == '1':
                    self._show_all_students()
                elif choice == '2':
                    self._prompt_add_student()
                elif choice == '3':
                    self._prompt_delete_student()
                elif choice == '4':
                    self._show_4th_year_no_scholarship()
                elif choice == '5':
                    self._prompt_save()
                elif choice == '6':
                    self._prompt_load()
                elif choice == '0':
                    print("Дякуємо за використання. Збереження...")
                    self._prompt_save(autosave=True)  # Автозбереження
                    break
                else:
                    print("Некоректний вибір. Спробуйте ще раз.")

            # Єдине місце обробки ВСІХ очікуваних помилок з BLL
            except StudentServiceException as e:
                print(f"\n[ПОМИЛКА БІЗНЕС-ЛОГІКИ]: {e}")
            except ValueError as e:
                print(f"\n[ПОМИЛКА ВВОДУ]: Некоректний формат даних (напр. {e}).")
            except Exception as e:
                print(f"\n[КРИТИЧНА ПОМИЛКА]: {e}")

    def _show_all_students(self):
        students = self._service.get_all_students()
        if not students:
            print("\nСписок студентів порожній.")
            return

        print("\n[--- Список Студентів ---]")
        for student in students:
            print(f"  > {student}")

    def _prompt_add_student(self):
        print("\n[--- Додавання Студента ---]")
        last_name = input("Прізвище: ")
        first_name = input("Ім'я: ")
        course = int(input("Курс (1-6): "))
        student_id = input("Номер студ. квитка: ")
        scholarship = float(input("Розмір стипендії (0, якщо немає): "))
        passport_series = input("Серія паспорта: ")
        passport_number = input("Номер паспорта: ")

        dto = StudentDTO(
            last_name, first_name, course, student_id,
            scholarship, passport_series, passport_number
        )

        # BLL проведе валідацію і кине виняток, якщо щось не так
        self._service.add_student(dto)
        print("Студента успішно додано.")

    def _prompt_delete_student(self):
        student_id = input("Введіть ID студента для видалення: ")
        # BLL кине виняток, якщо ID не знайдено
        self._service.delete_student(student_id)
        print("Студента успішно видалено.")

    def _show_4th_year_no_scholarship(self):
        students = self._service.get_4th_year_no_scholarship()
        print(f"\n[--- Студенти 4-го курсу без стипендії ({len(students)}) ---]")
        if not students:
            print("Таких студентів не знайдено.")
            return

        for student in students:
            print(f"  > {student}")

    def _prompt_save(self, autosave: bool = False):
        if autosave:
            # Тихе автозбереження у поточний файл
            self._service.save_data()
            print("Дані автоматично збережено.")
            return

        print("\n[--- Збереження Даних ---]")
        file_path = input("Введіть ім'я файлу (або Enter, щоб зберегти у поточний): ")

        if file_path:
            self._service.save_data(file_path)
            print(f"Дані збережено у {file_path}")
        else:
            self._service.save_data()
            print("Дані збережено у поточний файл.")

    def _prompt_load(self):
        print("\n[--- Завантаження Даних ---]")
        file_path = input("Введіть ім'я файлу для завантаження: ")
        self._service.load_data(file_path)
        print(f"Дані успішно завантажено з {file_path}")