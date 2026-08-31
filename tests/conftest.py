import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

import app.database.models  # noqa: F401
from app.core.security import create_access_token
from app.database.base import Base
from app.database.session import get_db
from app.features.roles.models.role import Role
from app.features.users.models import User
from main import app


@pytest.fixture()
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, expire_on_commit=False)
    with session_factory() as session:
        yield session
    Base.metadata.drop_all(engine)


@pytest.fixture()
def seeded(db: Session):
    user_role = Role(role_name="User")
    admin_role = Role(role_name="Admin")
    db.add_all([user_role, admin_role])
    db.flush()
    admin = User(phone_number="09120000001", role_id=admin_role.id)
    user = User(phone_number="09120000002", role_id=user_role.id)
    inactive = User(
        phone_number="09350000003", role_id=user_role.id, is_active=False
    )
    db.add_all([admin, user, inactive])
    db.commit()
    return {"admin": admin, "user": user, "inactive": inactive,
            "admin_role": admin_role, "user_role": user_role}


@pytest.fixture()
def client(db: Session):
    def override_db():
        yield db

    app.dependency_overrides[get_db] = override_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def authenticate(client: TestClient, user: User) -> None:
    client.cookies.set(
        "access_token", create_access_token({"sub": str(user.id)})
    )
    client.cookies.set("csrf_token", "test-csrf")
    client.headers["X-CSRF-Token"] = "test-csrf"
