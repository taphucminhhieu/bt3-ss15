from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List


class CourseBase(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class StudentCourseResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseBase]

    class Config:
        from_attributes = True


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentResponse(EnrollmentCreate):
    id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True
