<<<<<<< HEAD
students = {
    1: {
        "id": 1,
        "name": "Rahul Patel",
        "email": "rahul@example.com",
        "course": "B.Tech Computer Engineering",
        "semester": 5
    },
    2: {
        "id": 2,
        "name": "Amit Shah",
        "email": "amit@example.com",
        "course": "BCA",
        "semester": 3
    },
    3: {
        "id": 3,
        "name": "Priya Patel",
        "email": "priya@example.com",
        "course": "MCA",
        "semester": 2
    },
    4: {
        "id": 4,
        "name": "Karan Joshi",
        "email": "karan@example.com",
        "course": "B.Tech IT",
        "semester": 4
    },
    5: {
        "id": 5,
        "name": "Neha Desai",
        "email": "neha@example.com",
        "course": "BCA",
        "semester": 6
    }
}

def create_student(student):
    new_id = max(students.keys(), default=0) + 1

    student_data = student.model_dump()
    student_data["id"] = new_id

    students[new_id] = student_data
    return student_data


def get_all_students():
    return list(students.values())


def get_student_by_id(student_id):
    return students.get(student_id)


def update_student(student_id, student):
    if student_id not in students:
        return None

    student_data = student.model_dump()
    student_data["id"] = student_id

    students[student_id] = student_data
    return student_data


def delete_student(student_id):
    if student_id not in students:
        return False

    del students[student_id]
    return True
=======
from models.student_model import Student, StudentCreate
from typing import Optional


# In-memory storage
students = []

# Automatically generate student IDs
next_id = 1


def create_student(student_data: StudentCreate) -> Student:
    global next_id

    student = Student(
        id=next_id,
        name=student_data.name,
        email=student_data.email,
        course=student_data.course,
        semester=student_data.semester
    )

    students.append(student)
    next_id += 1

    return student


def get_all_students():
    return students


def get_student_by_id(student_id: int) -> Optional[Student]:
    for student in students:
        if student.id == student_id:
            return student

    return None


def update_student(student_id: int, student_data: StudentCreate):
    for index, student in enumerate(students):
        if student.id == student_id:

            updated_student = Student(
                id=student_id,
                name=student_data.name,
                email=student_data.email,
                course=student_data.course,
                semester=student_data.semester
            )

            students[index] = updated_student

            return updated_student

    return None


def delete_student(student_id: int) -> bool:
    for index, student in enumerate(students):
        if student.id == student_id:
            students.pop(index)
            return True

    return False
>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d
