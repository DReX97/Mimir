from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class CourseResponse(BaseModel):
    id: int
    code: str
    name: str

    model_config = ConfigDict(from_attributes=True)


class AcademicYearResponse(BaseModel):
    id: int
    course_id: int
    year_number: int

    model_config = ConfigDict(from_attributes=True)


class ModuleResponse(BaseModel):
    id: int
    academic_year_id: int
    code: str
    name: str

    model_config = ConfigDict(from_attributes=True)

#validates incoming post creation data.
class PostCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1, max_length=5000)
    module_id: int | None = Field(default=None, gt=0)

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

#defines the data returned by the post API.
class PostResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    module_id: int | None
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)