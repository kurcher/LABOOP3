# Головний файл (точка входу)

from dal.entity_context import EntityContext
from bll.entity_service import StudentService
from pl.menu import Menu

# Імпортуємо всі реалізації провайдерів
from dal.json_provider import JsonProvider
from dal.xml_provider import XmlProvider
from dal.pickle_provider import PickleProvider
from dal.csv_provider import CsvProvider
from dal.data_provider import DataProvider


def choose_provider() -> DataProvider:
    """
    Функція для вибору типу серіалізації (вимога на "відмінно").
    """
    print("Оберіть тип серіалізації (формат файлу):")
    print("1. JSON (.json)")
    print("2. XML (.xml)")
    print("3. Pickle (.pkl) - бінарний")
    print("4. CSV (.csv) - \"користувацький\"")

    while True:
        choice = input("Ваш вибір (1-4): ")
        if choice == '1':
            print("Обрано JSON.\n")
            return JsonProvider()
        elif choice == '2':
            print("Обрано XML.\n")
            return XmlProvider()
        elif choice == '3':
            print("Обрано Pickle (бінарний).\n")
            return PickleProvider()
        elif choice == '4':
            print("Обрано CSV.\n")
            return CsvProvider()
        else:
            print("Некоректний вибір. Спробуйте ще раз.")


def main():
    """
    Головна функція:
    1. Створює залежності (Dependency Injection).
    2. Запускає PL (Menu).
    """

    # 1. Користувач обирає тип провайдера (PL)
    provider = choose_provider()

    # 2. Створюємо об'єкти, "інжектуючи" залежності (DAL -> BLL -> PL)
    context = EntityContext(provider)  # DAL
    service = StudentService(context)  # BLL (залежить від DAL)
    menu = Menu(service)  # PL (залежить від BLL)

    # 3. Запускаємо головне меню
    menu.main_menu()


if __name__ == "__main__":
    main()