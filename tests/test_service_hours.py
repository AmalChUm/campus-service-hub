import pytest
import app as app_module


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setitem(app_module.app.config, "TESTING", True)

    with app_module.app.test_client() as test_client:
        yield test_client


@pytest.fixture
def services(monkeypatch):
    records = [
        {
            "id": "cafeteria",
            "name": "Campus Cafeteria",
            "hours": "Monday-Friday: 08:00-16:00",
        },
        {
            "id": "library",
            "name": "Campus Library",
            "hours": "Monday-Friday: 09:00-17:00",
        },
    ]

    monkeypatch.setattr(app_module, "load_services", lambda: records)
    return records


def test_service_hours_valid(client, services):
    response = client.get("/services/library/hours")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {
        "id": services[1]["id"],
        "name": services[1]["name"],
        "hours": services[1]["hours"],
    }


def test_service_hours_unknown(client, services):
    response = client.get("/services/unknown-service/hours")

    assert response.status_code == 404
    assert response.is_json
    assert response.get_json() == {
        "error": "service not found",
        "id": "unknown-service",
    }