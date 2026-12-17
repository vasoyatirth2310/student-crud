<<<<<<< HEAD
from fastapi import APIRouter, HTTPException, status, Response

from models.student_model import StudentCreate, Student
from controllers import student_controller
=======
from fastapi import APIRouter, HTTPException, status
from typing import List

from models.student_model import Student, StudentCreate
from controllers.student_controller import (
    create_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)

>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. Create Student
<<<<<<< HEAD
@router.post("/", response_model=Student,
             status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    return student_controller.create_student(student)


# 2. Read All Students
@router.get("/", response_model=list[Student])
def get_all_students():
    return student_controller.get_all_students()


# 3. Read Student By ID
@router.get("/{student_id}", response_model=Student)
def get_student(student_id: int):
    student = student_controller.get_student_by_id(student_id)
=======
@router.post(
    "",
    response_model=Student,
    status_code=status.HTTP_201_CREATED
)
def create_student_api(student: StudentCreate):
    return create_student(student)


# 2. Read All Students
@router.get(
    "",
    response_model=List[Student],
    status_code=status.HTTP_200_OK
)
def get_all_students_api():
    return get_all_students()


# 3. Read Student by ID
@router.get(
    "/{student_id}",
    response_model=Student,
    status_code=status.HTTP_200_OK
)
def get_student_api(student_id: int):

    student = get_student_by_id(student_id)
>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. Update Student
<<<<<<< HEAD
@router.put("/{student_id}", response_model=Student)
def update_student(student_id: int, student: StudentCreate):
    updated = student_controller.update_student(
        student_id, student
    )

    if updated is None:
=======
@router.put(
    "/{student_id}",
    response_model=Student,
    status_code=status.HTTP_200_OK
)
def update_student_api(
    student_id: int,
    student: StudentCreate
):

    updated_student = update_student(
        student_id,
        student
    )

    if updated_student is None:
>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

<<<<<<< HEAD
    return updated


# 5. Delete Student
@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int):
    deleted = student_controller.delete_student(student_id)
=======
    return updated_student


# 5. Delete Student
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_student_api(student_id: int):

    deleted = delete_student(student_id)
>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

<<<<<<< HEAD
    return Response(status_code=204)
=======
    return None
>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d
