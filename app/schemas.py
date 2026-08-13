from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class ClassroomResponse(BaseModel):
    id: int
    class_code: str
    class_name: str
    class Config: from_attributes = True

class StudentBase(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    class_id: int

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    classroom: Optional[ClassroomResponse] = None
    class Config: from_attributes = True