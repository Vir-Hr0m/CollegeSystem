from py.load import (
    show_students,
    add_student,
    delete_student,
    find_student,
    add_grade,
    average_grade,
    student_rating,
    best_students,
    group_statistics,
    load_grades
)

print(show_students())
print(load_grades())
print(student_rating())
print(group_statistics())
print(add_student(1,'gbeaf',16))