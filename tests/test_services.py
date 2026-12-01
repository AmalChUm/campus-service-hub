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

## testing for sorting functionality

# Optional Sorting Tests

def test_services_without_sort(client):
    # Check that an empty sort parameter preserves the original order
    original = client.get("/services").get_json()
    response = client.get("/services?sort=").get_json()

    assert response == original


@pytest.mark.parametrize("sort, reverse", [
    ("name", False),   # Test ascending alphabetical order (A-Z)
    ("-name", True),   # Test descending alphabetical order (Z-A)
])
def test_services_sorting(client, sort, reverse):

    # Get the original list of services before sorting
    original_response = client.get("/services")

    # Make sure the original request was successful
    assert original_response.status_code == 200

    original = original_response.get_json()

    # Request the services using the selected sorting option
    response = client.get(f"/services?sort={sort}")

    # Make sure the sorting request was successful
    assert response.status_code == 200

    services = response.get_json()

    # Extract service names and convert them to lowercase
    # This allows sorting to be checked regardless of capitalization
    names = [s["name"].casefold() for s in services]

    # Verify that the services are in the requested alphabetical order
    assert names == sorted(names, reverse=reverse)

    # Extract the IDs from the original and sorted service lists
    # Sorting should rearrange services, not remove or duplicate them
    original_ids = sorted(s["id"] for s in original)
    sorted_ids = sorted(s["id"] for s in services)

    # Verify that both lists contain exactly the same service IDs
    assert sorted_ids == original_ids


def test_services_invalid_sort(client):
    # Check that unsupported sorting options return a 400 error
    response = client.get("/services?sort=date")

    assert response.status_code == 400
    assert response.get_json() == {"error": "Invalid sort parameter"}


def test_category_filter_with_sort(client):
    # Check that category filtering works with alphabetical sorting
    response = client.get("/services?category=academic&sort=name")
    assert response.status_code == 200

    services = response.get_json()
    assert all(s["category"] == "academic" for s in services)

    names = [s["name"].casefold() for s in services]
    assert names == sorted(names)


def test_search_with_sort(client):
    # Check that search results are sorted alphabetically
    response = client.get("/services?search=library&sort=name")
    assert response.status_code == 200

    assert [s["id"] for s in response.get_json()] == ["library"]

