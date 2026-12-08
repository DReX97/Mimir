from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Integer,
    String,
    Text,
    ForeignKey,
    UniqueConstraint,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


#Represents an academic course.
class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)


#Represents an academic year within a course.
class AcademicYear(Base):
    __tablename__ = "academic_years"

    __table_args__ = (
        UniqueConstraint(
            "course_id",
            "year_number",
            name="uq_course_year"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False
    )
    year_number: Mapped[int] = mapped_column(Integer, nullable=False)

    course: Mapped["Course"] = relationship()


#Represents a student within an academic year.
class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    academic_year_id: Mapped[int] = mapped_column(
        ForeignKey("academic_years.id"), nullable=False
    )
    display_name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(
        String(254), unique=True, nullable=False
    )

    academic_year: Mapped["AcademicYear"] = relationship()


#Represents a module within an academic year.
class Module(Base):
    __tablename__ = "modules"

    __table_args__ = (
        UniqueConstraint(
            "academic_year_id",
            "code",
            name="uq_year_module_code"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    academic_year_id: Mapped[int] = mapped_column(
        ForeignKey("academic_years.id"), nullable=False
    )
    code: Mapped[str] = mapped_column(String(50), nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)

    academic_year: Mapped["AcademicYear"] = relationship()


#Represents a course or module discussion post.
class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id"), nullable=False
    )
    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False
    )
    module_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("modules.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    student: Mapped["Student"] = relationship()
    course: Mapped["Course"] = relationship()
    module: Mapped[Optional["Module"]] = relationship()