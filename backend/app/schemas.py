from pydantic import BaseModel, ConfigDict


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