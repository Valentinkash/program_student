from tkinter.font import names
from dataclasses import dataclass, field
from typing import Dict, List, Optional
import random

# Список предметов
SUBJECTS = ["Английский", "Математика", "Технология разработки ПО", "Физкультура", "Основы алгоритмизации", "Инструментальные средства разработки ПО", "Операционные системы и среды"]

# Список ФИО
surname_m = ["Иванов", "Петров", "Сидоров", "Царенко", "Маргевич", "Филимонов", "Шиманский", "Суматов", "Полин", "Бакулин"]
surname_w = ["Иванова", "Петрова", "Сидорова", "Царенко", "Маргевич", "Филимонова", "Шиманская", "Суматова", "Полина", "Бакулина"]
names = ["Иван", "Петр", "Сергей", "Александр", "Александра", "Дмитрий", "Николай", "Роман", "Елена", "Анастасия", "Дарья", "Валентин", "Валентина", "Анна"]
patronymic_m = ["Иванович", "Петрович", "Сергеевич", "Александрович", "Дмитриевич", "Витальевич", "Николаевич", "Павлович", "Андреевич"]
patronymic_w = ["Ивановна", "Петровна", "Сергеевна", "Александровна", "Дмитриевна", "Витальевна", "Николаевна", "Павловна", "Андреевна"]

# Словарь для более точного определения пола
gender_names = {
    "Иван": "муж", "Петр": "муж", "Сергей": "муж", "Александр": "муж", "Дмитрий": "муж", "Николай": "муж",
    "Роман": "муж", "Валентин": "муж",
    "Александра": "жен", "Елена": "жен", "Анастасия": "жен", "Дарья": "жен", "Валентина": "жен", "Анна": "жен"}


@dataclass
class Subject:
    """Класс предмета"""
    name: str
    marks: List[int] = field(default_factory=list)  # Оценки (2-5)
    absences: int = 0  # Пропуски


@dataclass
class Student:
    """Класс студента"""
    full_name: str
    group: str
    subjects: Dict[str, Subject] = field(default_factory=dict)

    def __post_init__(self):
        """Инициализируем предметы для каждого студента"""
        for subject_name in SUBJECTS:
            self.subjects[subject_name] = Subject(name=subject_name)

    def calculate_average(self) -> Optional[float]:
        """Вычисляет средний балл по всем предметам"""
        total_marks = sum(sum(subj.marks) for subj in self.subjects.values())
        total_subjects = sum(len(subj.marks) for subj in self.subjects.values())
        return round(total_marks / total_subjects, 2) if total_subjects != 0 else None

    def report(self) -> str:
        """Отчет по успеваемости конкретного студента"""
        result = f"Студент: {self.full_name}\nГруппа: {self.group}\nСредний балл: {self.calculate_average() or '-'} "
        result += "\nПредметы:\n"
        for subject in self.subjects.values():
            avg_mark = round(sum(subject.marks) / len(subject.marks), 2) if subject.marks else '-'
            result += f"- {subject.name}: Средний балл - {avg_mark}, Пропущено занятий - {subject.absences}\n"
        return result


class UniversityReport:
    """Университетская система отчетности"""

    def __init__(self):
        self.students: Dict[str, Student] = {}

    def generate_report(self) -> str:
        """Генерация общего отчета по студентам"""
        reports = []
        for student in self.students.values():
            reports.append(student.report())
        return '\n'.join(reports)

    def add_student(self, student: Student):
        """Добавление студента в систему отчетности"""
        self.students[student.full_name] = student

    def generate_random_data(self, num_students: int = 5):
        """Генерирует случайные данные для указанного кол-ва студентов и добавляет их в систему"""
        for i in range(num_students):  # Создаем несколько студентов
            # Случайно выбираем имя студента
            name_stud = random.choice(names)

            gender = gender_names.get(name_stud, "муж")  # По умолчанию считаем мужским, если имени нет в словаре

            # Выбираем Фамилию в зависимости от пола
            if gender == "жен":
                surname = random.choice(surname_w)
            else:
                surname = random.choice(surname_m)

            # Выбираем отчество в зависимости от пола
            if gender == "жен":
                patronymic = random.choice(patronymic_w)
            else:
                patronymic = random.choice(patronymic_m)

            full_name = f"{surname} {name_stud} {patronymic}"
            group = f"ИС-{random.randint(11, 45)}"  # Пример генерации группы
            student = Student(full_name=full_name, group=group)

            # Генерируем случайные оценки и пропуски для каждого предмета
            for subject in student.subjects.values():
                subject.marks = [random.randint(2, 5) for i in range(random.randint(5, 15))]  # Случайное кол-во оценок от 5 до 15
                subject.absences = random.randint(0, 5)  # Случайное кол-во пропусков

            self.add_student(student)


def get_valid_marks(subject_name: str) -> List[int]:
    """Получает от пользователя список оценок для предмета, проверяя корректность ввода"""
    while True:
        try:
            marks_input = input(
                f"Введите оценки для предмета '{subject_name}' через пробел (или нажмите Enter, чтобы пропустить): ")
            if not marks_input:
                return []  # Если пользователь ничего не ввел, возвращаем пустой список

            marks = [int(mark) for mark in marks_input.split()]
            if all(2 <= mark <= 5 for mark in marks):
                return marks
            else:
                print("Оценки должны быть в диапазоне от 2 до 5.")
        except ValueError:
            print("Некорректный ввод. Введите числа, разделенные пробелами.")


def get_valid_absences(subject_name: str) -> int:
    """Получает от пользователя количество пропусков для предмета, проверяя корректность ввода"""
    while True:
        try:
            absences_input = input(
                f"Введите количество пропусков для предмета '{subject_name}' (или нажмите Enter, чтобы пропустить): ")
            if not absences_input:
                return 0  # Если пользователь ничего не ввел, возвращаем 0

            absences = int(absences_input)
            if absences >= 0:
                return absences
            else:
                print("Количество пропусков не может быть отрицательным.")
        except ValueError:
            print("Некорректный ввод. Введите целое число.")


def add_student_manually(report: UniversityReport):
    """Добавляет студента вручную, запрашивая данные через консоль"""
    full_name = input("Введите ФИО студента: ")
    group = input("Введите номер группы: ")

    new_student = Student(full_name=full_name, group=group)

    # Заполнение данных по предметам вручную
    for subject_name in SUBJECTS:
        new_student.subjects[subject_name].marks = get_valid_marks(subject_name)
        new_student.subjects[subject_name].absences = get_valid_absences(subject_name)

    report.add_student(new_student)
    print(f"Студент '{full_name}' успешно добавлен.")


def display_menu() -> str:
    """Отображает меню и возвращает выбор пользователя"""
    print("\nМеню:")
    print("1. Сгенерировать случайные данные")
    print("2. Добавить студента вручную")
    print("3. Вывести отчет")
    print("4. Выход")
    return input("Выберите действие: ")


# Пример использования:
if __name__ == "__main__":
    report_system = UniversityReport()

    while True:
        choice = display_menu()

        if choice == '1':
            try:
                num_students = int(input("Введите количество студентов для генерации: "))
                report_system.generate_random_data(num_students)
            except ValueError:
                print("Некорректный ввод. Введите целое число.")
        elif choice == '2':
            add_student_manually(report_system)
        elif choice == '3':
            print("\n--- Отчет по успеваемости студентов---")
            print(report_system.generate_report())
        elif choice == '4':
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите действие из меню.")