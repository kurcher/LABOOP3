# DAL - Data Access Layer
import xml.etree.ElementTree as ET
from typing import List
from .entity import Student
from .data_provider import DataProvider


class XmlProvider(DataProvider):
    """Реалізація XML серіалізації."""

    def save(self, file_path: str, data: List[Student]):
        root = ET.Element("students")
        for student in data:
            student_elem = ET.SubElement(root, "student")
            # Використовуємо .__dict__ для автоматичного перебору полів
            for key, val in student.__dict__.items():
                field_elem = ET.SubElement(student_elem, key)
                field_elem.text = str(val)

        tree = ET.ElementTree(root)
        tree.write(file_path, encoding='utf-8', xml_declaration=True)

    def load(self, file_path: str) -> List[Student]:
        tree = ET.parse(file_path)
        root = tree.getroot()
        students = []
        for student_elem in root.findall("student"):
            student_data = {}
            for field_elem in student_elem:
                key = field_elem.tag
                value = field_elem.text

                # Відновлюємо правильні типи даних
                if key == 'course':
                    value = int(value)
                elif key == 'scholarship':
                    value = float(value)

                student_data[key] = value
            students.append(Student.from_dict(student_data))
        return students