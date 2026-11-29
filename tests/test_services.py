import pytest
from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_services_returns_seed_data(client):
    response = client.get("/services")
    assert response.status_code == 200
    assert any(item["id"] == "library" for item in response.get_json())


def test_service_lookup(client):
    response = client.get("/services/library")
    assert response.status_code == 200
    assert response.get_json()["name"] == "University Library"


def test_missing_service_is_not_found(client):
    response = client.get("/services/does-not-exist")
    assert response.status_code == 404
    assert response.get_json()["error"] == "service not found"


def test_category_filter(client):
    response = client.get("/services?category=academic")
    assert response.status_code == 200
    assert all(item["category"] == "academic" for item in response.get_json())


def test_name_search(client):
    response = client.get("/services?search=library")
    assert response.status_code == 200
    assert [item["id"] for item in response.get_json()] == ["library"]


def test_service_count(client):
    response = client.get("/services/count")
    assert response.status_code == 200
    assert response.get_json()["count"] == 5


def test_services_sort_by_name(client):
    response = client.get("/services?sort=name")
    assert response.status_code == 200
    names = [item["name"] for item in response.get_json()]
    assert names == [
        "Academic Advising",
        "Campus Health Services",
        "Information Technology Support",
        "Peer Tutoring Center",
        "University Library",
    ]


def test_services_sort_by_name_descending(client):
    response = client.get("/services?sort=-name")
    assert response.status_code == 200
    names = [item["name"] for item in response.get_json()]
    assert names == [
        "University Library",
        "Peer Tutoring Center",
        "Information Technology Support",
        "Campus Health Services",
        "Academic Advising",
    ]


def test_services_filter_plus_sort(client):
    response = client.get("/services?category=academic&sort=name")
    assert response.status_code == 200
    records = response.get_json()
    assert [item["name"] for item in records] == [
        "Academic Advising",
        "Peer Tutoring Center",
        "University Library",
    ]
    assert all(item["category"] == "academic" for item in records)


def test_services_search_plus_sort(client):
    response = client.get("/services?search=a&sort=name")
    assert response.status_code == 200
    records = response.get_json()
    assert [item["name"] for item in records] == [
        "Academic Advising",
        "Campus Health Services",
        "Information Technology Support",
        "University Library",
    ]
    assert all("a" in item["id"].lower() or "a" in item["name"].lower() for item in records)


@pytest.mark.parametrize("sort", ["id", ""])
def test_services_invalid_sort(client, sort):
    response = client.get(f"/services?sort={sort}")
    assert response.status_code == 400
    assert "error" in response.get_json()
