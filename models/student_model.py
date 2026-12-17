<<<<<<< HEAD
from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: str = Field(..., pattern=r"^[\w.-]+@[\w.-]+\.\w+$")
    course: str = Field(..., min_length=2)
    semester: int = Field(..., ge=1, le=8)

=======
from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    course: str = Field(..., min_length=2)
    semester: int = Field(..., ge=1, le=8)


>>>>>>> e3ddcb14d56e0719a762ff057639b6ce0bd1574d
class Student(StudentCreate):
    id: int