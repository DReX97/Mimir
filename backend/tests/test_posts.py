import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine, get_db


@pytest.fixture
def client():
    #Create an isolated transaction for each test.
    with engine.connect() as connection:
        transaction = connection.begin()

        #override the normal database dependency.
        def override_get_db():
            with Session(
                bind=connection,
                join_transaction_mode="create_savepoint"
            ) as db:
                yield db

        app.dependency_overrides[get_db] = override_get_db

        try:
            with TestClient(app) as test_client:
                yield test_client

        finally:
            #restore the normal database dependency.
            app.dependency_overrides.pop(get_db, None)

            #remove database changes made during the test.
            transaction.rollback()


@pytest.fixture
def course(client):
    response = client.get("/courses")
    assert response.status_code == 200

    return next(
        course for course in response.json()
        if course["code"] == "BSHC-DEMO"
    )


@pytest.fixture
def module(client, course):
    #retrieve Year 4.
    response = client.get(
        f"/courses/{course['id']}/years"
    )
    assert response.status_code == 200

    year = next(
        year for year in response.json()
        if year["year_number"] == 4
    )

    #retrieve Cloud Application Development.
    response = client.get(
        f"/years/{year['id']}/modules"
    )
    assert response.status_code == 200

    return next(
        module for module in response.json()
        if module["code"] == "CAD"
    )


#Verify general post creation and course feed retrieval.
def test_create_general_post(client, course):
    response = client.post("/posts", json={
        "title": "Automated course post",
        "content": "Testing general course discussions.",
        "module_id": None
    })

    assert response.status_code == 201

    post = response.json()

    assert post["title"] == "Automated course post"
    assert post["course_id"] == course["id"]
    assert post["module_id"] is None
    assert post["student_id"] > 0
    assert post["created_at"] is not None

    response = client.get(
        f"/courses/{course['id']}/posts"
    )

    assert response.status_code == 200

    assert any(
        item["id"] == post["id"]
        for item in response.json()
    )


#Verify a module post appears in both feeds.
def test_create_module_post(client, course, module):
    response = client.post("/posts", json={
        "title": "Automated module post",
        "content": "Testing module-specific discussions.",
        "module_id": module["id"]
    })

    assert response.status_code == 201

    post = response.json()

    assert post["module_id"] == module["id"]
    assert post["course_id"] == course["id"]

    #verify the post appears in the shared course feed.
    course_response = client.get(
        f"/courses/{course['id']}/posts"
    )

    assert course_response.status_code == 200

    assert any(
        item["id"] == post["id"]
        for item in course_response.json()
    )

    #verify the same post appears in the module feed.
    module_response = client.get(
        f"/modules/{module['id']}/posts"
    )

    assert module_response.status_code == 200

    module_posts = module_response.json()

    assert any(
        item["id"] == post["id"]
        for item in module_posts
    )

    #verify unrelated posts are excluded.
    assert all(
        item["module_id"] == module["id"]
        for item in module_posts
    )


#Verify invalid request data is rejected.
@pytest.mark.parametrize("payload", [
    {"title": "", "content": "Valid content"},
    {"title": "Valid title", "content": "   "},
    {"title": "a" * 201, "content": "Valid content"},
    {"title": "Valid title", "content": "a" * 5001},
    {"title": "Valid title", "content": "Content",
     "module_id": 0},
    {"title": "Valid title", "content": "Content",
     "student_id": 1}
])
def test_invalid_post_data(client, payload):
    response = client.post("/posts", json=payload)

    assert response.status_code == 422


#Verify a non-existent module cannot be associated.
def test_create_post_invalid_module(client):
    response = client.post("/posts", json={
        "title": "Invalid module test",
        "content": "Testing module association.",
        "module_id": 99999
    })

    assert response.status_code == 400
    assert response.json()["detail"] == "Module not found"


#Verify requests for non-existent feeds are handled.
@pytest.mark.parametrize("endpoint", [
    "/courses/99999/posts",
    "/modules/99999/posts"
])
def test_feed_not_found(client, endpoint):
    response = client.get(endpoint)

    assert response.status_code == 404
