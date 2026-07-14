from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # ===========================
    # LỖI 1:
    # Sai:
    # students = relationship("Student", back_populates="department_id")
    #
    # Nguyên nhân:
    # back_populates phải trỏ đến relationship "department"
    # chứ KHÔNG phải khóa ngoại department_id.
    #
    # Đúng:
    # ===========================
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)

    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")

    # ===========================
    # LỖI 2:
    # Quan hệ 1-1 nhưng thiếu uselist=False
    #
    # Sai:
    # profile = relationship("Profile", back_populates="student")
    #
    # Đúng:
    # ===========================
    profile = relationship(
        "Profile",
        back_populates="student",
        uselist=False
    )

    # ===========================
    # LỖI 3:
    # Quan hệ N-N nhưng thiếu secondary=student_course
    #
    # Sai:
    # courses = relationship("Course", back_populates="students")
    #
    # Đúng:
    # ===========================
    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))

    # ===========================
    # LỖI 2 (tiếp):
    #
    # Sai:
    # student_id = Column(Integer, ForeignKey("students.id"))
    #
    # Thiếu unique=True nên
    # một Student có thể có nhiều Profile.
    #
    # Đúng:
    # ===========================
    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True
    )

    student = relationship(
        "Student",
        back_populates="profile"
    )


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    # ===========================
    # LỖI 3 (tiếp):
    #
    # Sai:
    # students = relationship("Student", back_populates="courses")
    #
    # Thiếu secondary=student_course
    #
    # Đúng:
    # ===========================
    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )