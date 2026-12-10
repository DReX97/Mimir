from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from ..models import Post, Student, Module
from ..schemas import PostCreate


#Retrieve the synthetic student used for the local prototype.
#Replace this with authenticated student retrieval after the midpoint.
def get_demo_student(db: Session):
    statement = select(Student).where(
        Student.email == "student2@example.com"
    )

    return db.scalar(statement)


#Create and persist a new discussion post.
def create_post(
    db: Session,
    post_data: PostCreate,
    student: Student
):
    #Determine the course from the student's academic year.
    course_id = student.academic_year.course_id

    #validate the optional module association.
    if post_data.module_id is not None:
        module = db.get(Module, post_data.module_id)

        if module is None:
            raise ValueError("Module not found")

        #ensure the module belongs to the student's course.
        if module.academic_year.course_id != course_id:
            raise ValueError(
                "Module does not belong to the student's course"
            )

    #Create a new SQLAlchemy Post object.
    post = Post(
        student_id=student.id,
        course_id=course_id,
        module_id=post_data.module_id,
        title=post_data.title,
        content=post_data.content
    )

    #Save the post and retrieve database-generated values.
    try:
        db.add(post)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(post)

    return post


#Retrieve all posts associated with a course.
def get_course_posts(db: Session, course_id: int):
    statement = (
        select(Post)
        .where(Post.course_id == course_id)
        .order_by(Post.created_at.desc(), Post.id.desc())
    )

    return db.scalars(statement).all()


#Retrieve posts associated with a specific module.
def get_module_posts(
    db: Session,
    course_id: int,
    module_id: int
):
    statement = (
        select(Post)
        .where(
            Post.course_id == course_id,
            Post.module_id == module_id
        )
        .order_by(Post.created_at.desc(), Post.id.desc())
    )

    return db.scalars(statement).all()
