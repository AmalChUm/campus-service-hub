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


def test_whitespace_only_filters_are_ignored(client):
    response = client.get("/services?category=   &search=%20%20")
    assert response.status_code == 200
    assert len(response.get_json()) == 5


def test_filter_at_max_length_boundary(client):
    boundary_category = "a" * 50
    response = client.get(f"/services?category={boundary_category}")
    assert response.status_code == 200
    assert response.get_json() == []


def test_filter_exceeding_max_length_returns_400(client):
    over_limit_search = "x" * 51
    response = client.get(f"/services?search={over_limit_search}")
    assert response.status_code == 400
    data = response.get_json()
    assert isinstance(data, dict)
    assert "error" in data and data["error"]


def test_case_insensitive_filtering_still_works(client):
    cat_response = client.get("/services?category=AcAdEmIc")
    assert cat_response.status_code == 200
    assert all(item["category"].lower() == "academic" for item in cat_response.get_json())

    search_response = client.get("/services?search=LiBrArY")
    assert search_response.status_code == 200
    assert [item["id"] for item in search_response.get_json()] == ["library"]