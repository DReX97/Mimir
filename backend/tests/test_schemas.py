import json

import pytest
from pydantic import ValidationError

from app.models import Course, AcademicYear, Module
from app.schemas import (
    CourseResponse,
    AcademicYearResponse,
    ModuleResponse
)


def test_course_response():
    #Create a course ORM object.
    course = Course(
        id=1,
        code="BSHC-DEMO",
        name="BSc (Hons) Computing"
    )

    response = CourseResponse.model_validate(course)

    assert response.id == 1
    assert response.code == "BSHC-DEMO"
    assert response.name == "BSc (Hons) Computing"


def test_academic_year_response():
    #Create an academic year ORM object.
    year = AcademicYear(
        id=1,
        course_id=1,
        year_number=1
    )

    response = AcademicYearResponse.model_validate(year)

    assert response.id == 1
    assert response.course_id == 1
    assert response.year_number == 1


def test_module_response():
    #Create a module ORM object.
    module = Module(
        id=1,
        academic_year_id=1,
        code="DM",
        name="Discrete Mathematics"
    )

    response = ModuleResponse.model_validate(module)

    assert response.id == 1
    assert response.academic_year_id == 1
    assert response.code == "DM"
    assert response.name == "Discrete Mathematics"

    #Verify JSON serialisation.
    assert json.loads(response.model_dump_json()) == {
        "id": 1,
        "academic_year_id": 1,
        "code": "DM",
        "name": "Discrete Mathematics"
    }


def test_invalid_course_response():
    #Verify that an invalid ID is rejected.
    with pytest.raises(ValidationError):
        CourseResponse(
            id="invalid",
            code="BSHC-DEMO",
            name="BSc (Hons) Computing"
        )