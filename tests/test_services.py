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
@pytest.mark.parametrize("parameter", ["category", "search"])
def test_whitespace_only_filter_is_ignored(client, parameter):
    response = client.get(f"/services?{parameter}=%20%20%20")

    assert response.status_code == 200
    assert len(response.get_json()) == 5


@pytest.mark.parametrize(
    ("parameter", "value", "expected_ids"),
    [
        ("category", "  ACADEMIC  ", ["library", "advising", "tutoring"]),
        ("search", "  LIBRARY  ", ["library"]),
    ],
)
def test_filter_trims_whitespace_and_ignores_case(
    client, parameter, value, expected_ids
):
    response = client.get("/services", query_string={parameter: value})

    assert response.status_code == 200
    assert [item["id"] for item in response.get_json()] == expected_ids


@pytest.mark.parametrize("parameter", ["category", "search"])
def test_filter_accepts_exactly_100_characters(client, parameter):
    response = client.get(
        "/services",
        query_string={parameter: "x" * 100},
    )

    assert response.status_code == 200
    assert response.get_json() == []


@pytest.mark.parametrize("parameter", ["category", "search"])
def test_filter_rejects_101_characters(client, parameter):
    response = client.get(
        "/services",
        query_string={parameter: "x" * 101},
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": f"{parameter} must not exceed 100 characters"
    }


@pytest.mark.parametrize("parameter", ["category", "search"])
def test_padding_does_not_count_toward_filter_limit(client, parameter):
    padded_value = f"  {'x' * 100}  "
    response = client.get(
        "/services",
        query_string={parameter: padded_value},
    )

    assert response.status_code == 200
    assert response.get_json() == []


@pytest.mark.parametrize(
    ("long_parameter", "valid_parameter", "valid_value"),
    [
        ("category", "search", "library"),
        ("search", "category", "academic"),
    ],
)
def test_over_limit_filter_is_rejected_even_with_valid_other_filter(
    client, long_parameter, valid_parameter, valid_value
):
    response = client.get(
        "/services",
        query_string={
            long_parameter: "x" * 101,
            valid_parameter: valid_value,
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == (
        f"{long_parameter} must not exceed 100 characters"
    )