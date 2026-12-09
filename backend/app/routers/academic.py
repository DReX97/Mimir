from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import (
    CourseResponse,
    AcademicYearResponse,
    ModuleResponse
)
from ..services import academic_service


router = APIRouter(tags=["Academic"])


@router.get("/courses", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return academic_service.get_courses(db)


@router.get(
    "/courses/{course_id}/years",
    response_model=list[AcademicYearResponse]
)
def get_academic_years(
    course_id: int,
    db: Session = Depends(get_db)
):
    #Verify that the requested course exists.
    if academic_service.get_course(db, course_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return academic_service.get_academic_years(db, course_id)


@router.get(
    "/years/{year_id}/modules",
    response_model=list[ModuleResponse]
)
def get_modules(
    year_id: int,
    db: Session = Depends(get_db)
):
    #Verify that the requested academic year exists.
    if academic_service.get_academic_year(db, year_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Academic year not found"
        )

    return academic_service.get_modules(db, year_id)