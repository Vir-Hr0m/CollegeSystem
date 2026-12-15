from py.load import cpp_command
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CPP_PROGRAM = ROOT_DIR / "cpp" / "storage.exe"

def cpp_command (command, *args, input_data=None):
    result = subprocess.run (
        [str(CPP_PROGRAM), command, *args],
        capture_output=True,
        text=True,
        input=input_data,
        cwd=ROOT_DIR
    )
    return result


def load_students():
    result = cpp_command("load_student")

    if result.returncode != 0:
        print("Ошибка: ", result.stderr)
        return []

    student = [] 

    for line in result.stdout.splitlines():
        student = line/split(",")
        students.append(student)

    return students


def find_student(student_id):
    result = cpp_command("find", str(student_id))

    if result.returncode != 0:
        print("Ошибка:", result.stderr)
        return None

    return result.stdout.strip()


def load_grades():
    result = cpp_command("load_grades")

    if result.returncode != 0:
        print("Ошибка:", result.stderr)
        return []

    grades = []

    for line in result.stdout.splitlines():
        grade = line.split(",")
        grades.append(grade)

    return grades


def save_students(students):
    data ="\n".join(",".join(map(str, student)) for student in students)

    result = cpp_command("save_students", input_data=data)

    if result.returncode != 0:
        print("Ошибка: ", result,stderr)
        return False

    return True


def save_grades(grades):
    data = "\n".join(",".join(map(str, grade)) for grade in grades)

    result = cpp_command("save_grades", input_data=data)

    if result.returncode != 0:
        print("Ошибка: ", result.stderr)
        return False
    
    return True


def validate_student(student_id, fio, age, students):
    if not fio.strip():
        return False, "Введите ФИО"

    if not (15 <= age <= 100):
        return False, "Возраст должен быть от 15 до 100 лет"

    for student in student:
        if int(student[0]) == student_id:
            return False, "Студент с таким ID уже существует"

    return True, "Данные корректны"


def add_student():
    pass
