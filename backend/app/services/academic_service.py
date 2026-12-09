from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Course, AcademicYear, Module


def get_courses(db: Session):
    #Retrieve all available courses.
    statement = select(Course).order_by(Course.name)

    return db.scalars(statement).all()


def get_course(db: Session, course_id: int):
    #Retrieve a course by its primary key.
    return db.get(Course, course_id)


def get_academic_years(db: Session, course_id: int):
    #Retrieve academic years belonging to a course.
    statement = (
        select(AcademicYear)
        .where(AcademicYear.course_id == course_id)
        .order_by(AcademicYear.year_number)
    )

    return db.scalars(statement).all()


def get_academic_year(db: Session, year_id: int):
    #Retrieve an academic year by its primary key.
    return db.get(AcademicYear, year_id)


def get_modules(db: Session, year_id: int):
    #Retrieve modules belonging to an academic year.
    statement = (
        select(Module)
        .where(Module.academic_year_id == year_id)
        .order_by(Module.name)
    )

    return db.scalars(statement).all()