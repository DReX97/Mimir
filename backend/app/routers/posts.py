from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Module
from ..schemas import PostCreate, PostResponse
from ..services import academic_service, post_service


router = APIRouter(tags=["Posts"])


#Create a discussion post using the temporary demo student.
@router.post(
    "/posts",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED
)
def create_post(
    post_data: PostCreate,
    db: Session = Depends(get_db)
):
    #temporary author until authentication is implemented.
    student = post_service.get_demo_student(db)

    if student is None:
        raise HTTPException(
            status_code=503,
            detail="Demo student is unavailable"
        )

    try:
        return post_service.create_post(
            db, post_data, student
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


#Retrieve all discussions belonging to a course.
@router.get(
    "/courses/{course_id}/posts",
    response_model=list[PostResponse]
)
def get_course_posts(
    course_id: int,
    db: Session = Depends(get_db)
):
    if academic_service.get_course(db, course_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return post_service.get_course_posts(db, course_id)


#Retrieve discussions belonging to a specific module.
@router.get(
    "/modules/{module_id}/posts",
    response_model=list[PostResponse]
)
def get_module_posts(
    module_id: int,
    db: Session = Depends(get_db)
):
    module = db.get(Module, module_id)

    if module is None:
        raise HTTPException(
            status_code=404,
            detail="Module not found"
        )

    course_id = module.academic_year.course_id

    return post_service.get_module_posts(
        db, course_id, module_id
    )
