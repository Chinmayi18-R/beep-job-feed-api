
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_jobs_endpoint():
    response = client.get("/jobs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert response.json()


def test_city_filter():
    response = client.get("/jobs", params={"city": "PUNE"})
    assert response.status_code == 200

    jobs = response.json()
    assert jobs
    assert all(job["city"] == "Pune" for job in jobs)


def test_combined_filters():
    response = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"},
    )
    assert response.status_code == 200

    jobs = response.json()
    assert jobs

    for job in jobs:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()


def test_newest_first():
    response = client.get("/jobs")
    assert response.status_code == 200

    dates = [job["posted_on"] for job in response.json()]
    assert dates == sorted(dates, reverse=True)


def test_no_results():
    response = client.get(
        "/jobs",
        params={"city": "Nonexistent City"},
    )
    assert response.status_code == 200
    assert response.json() == []


def test_invalid_boolean():
    response = client.get(
        "/jobs",
        params={"fresher_only": "invalid"},
    )
    assert response.status_code == 422
