import pytest

from fastapi.testclient import TestClient
from typing import Dict


PREFIX = "/api/v1"

# Health

def test_health(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OK"
    assert "debug" in data

# Buildings

@pytest.fixture
def building_id(client: TestClient):
    payload = {
        "address": "ул. Тестовая, д. 1",
        "coordinates": [37.6173, 55.7558],
    }

    response = client.post(f"{PREFIX}/buildings", json=payload)
    assert response.status_code == 201
    bid = response.json()["building_id"]
    yield bid
    client.delete(f"{PREFIX}/buildings/{bid}")


def test_create_building(client: TestClient):
    payload = {
        "address": "ул. Создаваемая, д. 2",
        "coordinates": [37.6180, 55.7560],
    }
    response = client.post(f"{PREFIX}/buildings", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "building_id" in data
    assert isinstance(data["building_id"], int)
    client.delete(f"{PREFIX}/buildings/{data['building_id']}")


def test_get_building(client: TestClient, building_id: int):
    response = client.get(f"{PREFIX}/buildings/{building_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == building_id
    assert data["address"] == "ул. Тестовая, д. 1"
    assert data["coordinates"] == [37.6173, 55.7558]
    assert "created_at" in data
    assert "updated_at" in data


def test_get_building_not_found(client: TestClient):
    response = client.get(f"{PREFIX}/buildings/999999")
    assert response.status_code == 404


def test_update_building(client: TestClient, building_id: int):
    payload = {
        "address": "ул. Обновлённая, д. 1",
        "coordinates": [37.6180, 55.7565],
    }
    response = client.put(
        f"{PREFIX}/buildings/{building_id}", json=payload,
    )
    assert response.status_code == 204
    get_response = client.get(f"{PREFIX}/buildings/{building_id}")
    assert get_response.json()["address"] == "ул. Обновлённая, д. 1"
    assert get_response.json()["coordinates"] == [37.6180, 55.7565]


def test_get_near_buildings(client: TestClient, building_id: int):
    response = client.get(
        f"{PREFIX}/buildings/near",
        params={"coordinates": (37.6173, 55.7558), "radius": 5000},
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    ids = [bld["id"] for bld in data]
    assert building_id in ids

# --- Operations ---

@pytest.fixture
def operation_root_id(client: TestClient):
    response = client.post(
        f"{PREFIX}/operations",
        json={"name": "Тестовая операция корень", "parent_id": None},
    )
    assert response.status_code == 201
    oid = response.json()["operation_id"]
    yield oid
    client.delete(f"{PREFIX}/operations/{oid}")


@pytest.fixture
def operation_child_id(client: TestClient, operation_root_id: int):
    response = client.post(
        f"{PREFIX}/operations",
        json={"name": "Тестовая операция дочерняя", "parent_id": operation_root_id},
    )
    assert response.status_code == 201
    oid = response.json()["operation_id"]
    yield oid
    client.delete(f"{PREFIX}/operations/{oid}")


def test_create_operation_root(client: TestClient):
    response = client.post(
        f"{PREFIX}/operations",
        json={"name": "Корневая операция для теста", "parent_id": None},
    )
    assert response.status_code == 201
    data = response.json()
    assert "operation_id" in data
    client.delete(f"{PREFIX}/operations/{data['operation_id']}")


def test_get_operation(client: TestClient, operation_root_id: int, operation_child_id: int):
    response = client.get(
        f"{PREFIX}/operations/{operation_root_id}",
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == operation_root_id
    assert data["name"] == "Тестовая операция корень"
    assert data["level"] == 0
    assert data["parent_operation_id"] is None

    response_child = client.get(
        f"{PREFIX}/operations/{operation_child_id}",
    )
    assert response_child.status_code == 200
    child = response_child.json()
    assert child["parent_operation_id"] == operation_root_id
    assert child["level"] == 1


def test_update_operation(client: TestClient, operation_root_id: int):
    """PUT /operations/{id} обновляет операцию."""
    response = client.put(
        f"{PREFIX}/operations/{operation_root_id}",
        json={"name": "Обновлённое имя операции", "parent_id": None},
    )
    assert response.status_code == 204
    get_response = client.get(
        f"{PREFIX}/operations/{operation_root_id}",
    )
    assert get_response.json()["name"] == "Обновлённое имя операции"


def test_get_organizations_from_children(client: TestClient, operation_root_id: int):
    response = client.get(
        f"{PREFIX}/operations/{operation_root_id}/organizations",
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# Organizations

@pytest.fixture
def organization_id(client: TestClient, building_id: int, operation_root_id: int):
    payload = {
        "name": "ООО Тестовая",
        "phone_numbers": ["+7 (495) 000-00-00"],
        "building_id": building_id,
        "operation_ids": [operation_root_id],
    }
    response = client.post(
        f"{PREFIX}/organizations", json=payload,
    )
    assert response.status_code == 201
    oid = response.json()["organization_id"]
    yield oid
    client.delete(f"{PREFIX}/organizations/{oid}")


def test_create_organization(client: TestClient, building_id: int, operation_root_id: int):
    payload = {
        "name": "ИП Создаваемая",
        "phone_numbers": ["+7 (495) 111-11-11"],
        "building_id": building_id,
        "operation_ids": [operation_root_id],
    }
    response = client.post(
        f"{PREFIX}/organizations", json=payload,
    )
    assert response.status_code == 201
    data = response.json()
    assert "organization_id" in data
    client.delete(
        f"{PREFIX}/organizations/{data['organization_id']}",
    )

def test_get_organization(client: TestClient, organization_id: int):
    response = client.get(
        f"{PREFIX}/organizations/{organization_id}",
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == organization_id
    assert data["name"] == "ООО Тестовая"
    assert "phone_numbers" in data
    assert data["building_id"] > 0


def test_get_organizations_list(client: TestClient, organization_id: int, building_id: int):
    response = client.get(f"{PREFIX}/organizations")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

    response = client.get(
        f"{PREFIX}/organizations",
        params={"building_id": building_id},
    )
    assert response.status_code == 200
    data = response.json()
    assert any(org["id"] == organization_id for org in data)

    response = client.get(
        f"{PREFIX}/organizations",
        params={"name": "Тестовая"},
    )
    assert response.status_code == 200
    data = response.json()
    assert any(org["name"] == "ООО Тестовая" for org in data)


def test_update_organization(client: TestClient, organization_id: int, building_id: int, operation_root_id: int):
    payload = {
        "name": "ООО Обновлённая",
        "phone_numbers": ["+7 (495) 999-99-99"],
        "building_id": building_id,
        "operation_ids": [operation_root_id],
    }
    response = client.put(
        f"{PREFIX}/organizations/{organization_id}",
        json=payload,
    )
    assert response.status_code == 204
    get_response = client.get(
        f"{PREFIX}/organizations/{organization_id}",
    )
    assert get_response.json()["name"] == "ООО Обновлённая"
    assert get_response.json()["phone_numbers"] == ["+7 (495) 999-99-99"]


def test_get_near_organizations(client: TestClient):
    response = client.get(
        f"{PREFIX}/buildings/near/organizations",
        params={"coordinates": [37.6173, 55.7558], "radius": 5000},
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_organization(client: TestClient, building_id: int, operation_root_id: int):
    create = client.post(
        f"{PREFIX}/organizations",
        json={
            "name": "ООО На удаление",
            "phone_numbers": ["+7 (495) 000-00-01"],
            "building_id": building_id,
            "operation_ids": [operation_root_id],
        },
    )
    assert create.status_code == 201
    oid = create.json()["organization_id"]
    response = client.delete(
        f"{PREFIX}/organizations/{oid}",
    )
    assert response.status_code == 204
    get_response = client.get(
        f"{PREFIX}/organizations/{oid}",
    )
    assert get_response.status_code == 404


def test_delete_operation(client: TestClient):
    create = client.post(
        f"{PREFIX}/operations",
        json={"name": "Операция на удаление", "parent_id": None},
    )
    assert create.status_code == 201
    oid = create.json()["operation_id"]
    response = client.delete(
        f"{PREFIX}/operations/{oid}",
    )
    assert response.status_code == 204
    get_response = client.get(
        f"{PREFIX}/operations/{oid}",
    )
    assert get_response.status_code == 404


def test_delete_building(client: TestClient):
    create = client.post(
        f"{PREFIX}/buildings",
        json={
            "address": "ул. На удаление, 1",
            "coordinates": [37.6190, 55.7570],
        },
    )
    assert create.status_code == 201
    bid = create.json()["building_id"]
    response = client.delete(
        f"{PREFIX}/buildings/{bid}",
    )
    assert response.status_code == 204
    get_response = client.get(
        f"{PREFIX}/buildings/{bid}",
    )
    assert get_response.status_code == 404
