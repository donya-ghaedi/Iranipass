from tests.conftest import authenticate
from app.features.roles.models.permision import Permission
from app.features.roles.models.permision_role import PermissionRole
from app.features.roles.permission_repository import PermissionRepository
from app.features.roles.permissions import Permissions


def test_profile_only_updates_public_fields(client, seeded):
    authenticate(client, seeded["user"])
    response = client.patch(
        "/users/profile", json={"first_name": "Ali", "email": None}
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Ali"
    assert "password_hash" not in response.json()

    forbidden = client.patch("/users/profile", json={"role_id": 2})
    assert forbidden.status_code == 422


def test_regular_user_cannot_use_admin_list(client, seeded):
    authenticate(client, seeded["user"])
    assert client.get("/users").status_code == 403


def test_missing_or_inactive_identity_returns_401(client, seeded, db):
    assert client.get("/users/profile").status_code == 401

    authenticate(client, seeded["inactive"])
    assert client.get("/users/profile").status_code == 401

    client.cookies.clear()
    seeded["user_role"].is_active = False
    db.commit()
    authenticate(client, seeded["user"])
    assert client.get("/users/profile").status_code == 401


def test_permission_repository_uses_active_permission_role_links(db, seeded):
    permission = Permission(permission_name=Permissions.USERS_VIEW)
    db.add(permission)
    db.flush()
    link = PermissionRole(
        role_id=seeded["user_role"].id,
        permission_id=permission.id,
    )
    db.add(link)
    db.commit()

    repository = PermissionRepository(db)
    assert repository.role_has_permission(
        seeded["user_role"].id, Permissions.USERS_VIEW
    )

    link.is_active = False
    db.commit()
    assert not repository.role_has_permission(
        seeded["user_role"].id, Permissions.USERS_VIEW
    )


def test_admin_list_paginates_searches_and_filters(client, seeded):
    authenticate(client, seeded["admin"])
    active = client.get("/users?page=1&limit=1&phone=0912")
    assert active.status_code == 200
    assert active.json()["total"] == 2
    assert active.json()["page"] == 1
    assert active.json()["limit"] == 1
    assert len(active.json()["items"]) == 1

    inactive = client.get("/users?is_active=false")
    assert inactive.status_code == 200
    assert [item["id"] for item in inactive.json()["items"]] == [
        seeded["inactive"].id
    ]


def test_admin_can_create_update_role_and_reactivate(client, seeded):
    authenticate(client, seeded["admin"])
    created = client.post("/users", json={"phone_number": "09121111111"})
    assert created.status_code == 201
    user_id = created.json()["id"]
    assert created.json()["role_id"] == seeded["user_role"].id

    promoted = client.patch(
        f"/users/{user_id}/role", json={"role_id": seeded["admin_role"].id}
    )
    assert promoted.status_code == 200
    assert promoted.json()["role_id"] == seeded["admin_role"].id

    deactivated = client.patch(
        f"/users/{user_id}/status", json={"is_active": False}
    )
    assert deactivated.status_code == 200
    reactivated = client.patch(
        f"/users/{user_id}/status", json={"is_active": True}
    )
    assert reactivated.status_code == 200
    assert reactivated.json()["is_active"] is True


def test_last_active_admin_is_protected(client, seeded):
    authenticate(client, seeded["admin"])
    deactivation = client.patch(
        f"/users/{seeded['admin'].id}/status", json={"is_active": False}
    )
    assert deactivation.status_code == 409

    demotion = client.patch(
        f"/users/{seeded['admin'].id}/role",
        json={"role_id": seeded["user_role"].id},
    )
    assert demotion.status_code == 409


def test_phone_must_be_strict_iranian_format(client, seeded):
    authenticate(client, seeded["admin"])
    assert client.post("/users", json={"phone_number": "+989121234567"}).status_code == 422
    assert client.post("/users", json={"phone_number": "08123456789"}).status_code == 422
