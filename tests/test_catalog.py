from conftest import authenticate


def test_public_catalog_and_admin_service_fields(client, seeded):
    assert client.get("/categories").status_code == 200
    assert client.post("/categories", json={"category_name": "Accounts"}).status_code == 401

    authenticate(client, seeded["admin"])
    category = client.post("/categories", json={"category_name": "Accounts"})
    assert category.status_code == 201
    category_id = category.json()["id"]

    child = client.post("/categories", json={"category_name": "Games", "parent_id": category_id})
    assert child.status_code == 201

    created_service = client.post("/services", json={
        "category_id": category_id,
        "service_name": "Game account",
        "description": "A test service",
    })
    assert created_service.status_code == 201
    service_id = created_service.json()["id"]

    field = client.post(f"/services/{service_id}/fields", json={
        "title": "Username", "field_type": "text"
    })
    assert field.status_code == 201
    assert client.get(f"/services/{service_id}/fields").json()[0]["title"] == "Username"

    client.cookies.clear()
    assert client.get("/services").status_code == 200
    assert client.get(f"/services/{service_id}").status_code == 200
    assert client.delete(f"/services/{service_id}").status_code == 401
