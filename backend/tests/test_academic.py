import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.fixture
def course():
    #Retrieve the seeded demonstration course.
    response = client.get("/courses")
    assert response.status_code == 200

    courses = response.json()

    return next(
        course for course in courses
        if course["code"] == "BSHC-DEMO"
    )


@pytest.fixture
def academic_years(course):
    #Retrieve academic years for the demonstration course.
    response = client.get(f"/courses/{course['id']}/years")
    assert response.status_code == 200

    return response.json()


def test_get_courses(course):
    #Verify the demonstration course.
    assert course["name"] == "BSc (Hons) Computing"


def test_get_academic_years(academic_years):
    #Verify all four academic years are returned in order.
    year_numbers = [
        year["year_number"] for year in academic_years
    ]

    assert year_numbers == [1, 2, 3, 4]


@pytest.mark.parametrize(
    "year_number, expected_count",
    [(1, 10), (2, 10), (3, 5), (4, 7)]
)
def test_get_modules(academic_years, year_number, expected_count):
    #Find the database ID for the requested academic year.
    year = next(
        year for year in academic_years
        if year["year_number"] == year_number
    )

    response = client.get(f"/years/{year['id']}/modules")

    assert response.status_code == 200

    modules = response.json()

    assert len(modules) == expected_count

    #Verify modules belong to the requested academic year.
    assert all(
        module["academic_year_id"] == year["id"]
        for module in modules
    )

    #Verify Year 3 includes the internship discussion space.
    if year_number == 3:
        assert any(
            module["name"] == "Internship"
            for module in modules
        )


def test_course_not_found():
    response = client.get("/courses/99999/years")

    assert response.status_code == 404
    assert response.json()["detail"] == "Course not found"


def test_academic_year_not_found():
    response = client.get("/years/99999/modules")

    assert response.status_code == 404
    assert response.json()["detail"] == "Academic year not found"


def test_invalid_course_id():
    response = client.get("/courses/invalid/years")

    assert response.status_code == 422