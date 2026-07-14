from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from database import Base


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default="ACTIVE")

    # Quan hệ với Enrollment
    enrollments = relationship("Enrollment", back_populates="student")
    # Truy cập nhanh tới khóa học
    courses = relationship(
        "Course", secondary="enrollments", back_populates="students")


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    max_students = Column(Integer, nullable=False)

    enrollments = relationship("Enrollment", back_populates="course")
    students = relationship(
        "Student", secondary="enrollments", back_populates="courses")


class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    enrolled_at = Column(DateTime, default=func.now())

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
