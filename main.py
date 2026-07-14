from fastapi import FastAPI
from schemas import EnrollmentResponse, StudentCourseResponse, EnrollmentCreate

app = FastAPI()


@app.post("/enrollments", response_model=EnrollmentResponse)
def enroll_student(data: EnrollmentCreate):
    return {"id": 5, "student_id": data.student_id, "course_id": data.course_id, "enrolled_at": "2026-07-13T10:30:00"}


@app.get("/students/{student_id}/courses", response_model=StudentCourseResponse)
def get_student_courses(student_id: int):
    return {"student_id": student_id, "full_name": "Nguyễn Văn An", "courses": [{"id": 2, "name": "FastAPI Basic"}]}
