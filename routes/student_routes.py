
from fastapi import APIRouter, HTTPException, status, Response
from typing import List

from models.student_model import Student, StudentCreate
from controllers import student_controller

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. CREATE STUDENT
@router.post(
    "/",
    response_model=Student,
    status_code=status.HTTP_201_CREATED
)
def create_student_api(student: StudentCreate):
    return student_controller.create_student(student)


# 2. GET ALL STUDENTS
@router.get(
    "/",
    response_model=List[Student]
)
def get_all_students_api():
    return student_controller.get_all_students()


# 3. GET STUDENT BY ID
@router.get(
    "/{student_id}",
    response_model=Student
)
def get_student_api(student_id: int):
    student = student_controller.get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student


# 4. UPDATE STUDENT
@router.put(
    "/{student_id}",
    response_model=Student
)
def update_student_api(
    student_id: int,
    student: StudentCreate
):
    updated_student = student_controller.update_student(
        student_id, student
    )

    if updated_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return updated_student


# 5. DELETE STUDENT
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_student_api(student_id: int):
    deleted = student_controller.delete_student(student_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
