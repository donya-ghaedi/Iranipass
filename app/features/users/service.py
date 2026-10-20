from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.security import hash_password
from app.core.validators import validate_phone_number
from app.features.roles.repository import RoleRepository
from app.features.roles.service import RoleService
from app.features.users.models import User
from app.features.users.repository import UserRepository
from app.features.users.schema import UserCreate, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
        self.role_service = RoleService(RoleRepository(repository.db))

    def create_user(self, data: UserCreate, role_id: int) -> User:
        phone_number = validate_phone_number(data.phone_number)
        self.role_service.get_assignable_role(role_id)
        if self.repository.exists_phone(phone_number):
            raise HTTPException(status_code=409, detail="Phone number already exists.")

        user = User(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            phone_number=phone_number,
            password_hash=hash_password(data.password) if data.password else None,
            role_id=role_id,
        )
        try:
            return self.repository.create(user)
        except IntegrityError as exc:
            self.repository.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Phone number already exists.",
            ) from exc

    def create_admin_managed_user(self, data: UserCreate) -> User:
        role = self.role_service.get_default_user_role()
        return self.create_user(data, role.id)

    def get_user(self, user_id: int) -> User | None:
        return self.repository.get_by_id(user_id)

    def require_user(self, user_id: int) -> User:
        user = self.get_user(user_id)
        if user is None:
            raise HTTPException(status_code=404, detail="User not found.")
        return user

    def get_by_phone(self, phone_number: str) -> User | None:
        return self.repository.get_by_phone(validate_phone_number(phone_number))

    def list_users(self, *, page: int, limit: int, phone: str | None,
                   is_active: bool | None) -> dict:
        items, total = self.repository.get_all(
            page=page, limit=limit, phone=phone, is_active=is_active
        )
        return {"items": items, "total": total, "page": page, "limit": limit}

    def update_profile(self, user: User, data: UserUpdate) -> User:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(user, field, value)
        return self.repository.update(user)

    def update_role(self, user: User, role_id: int) -> User:
        new_role = self.role_service.get_assignable_role(role_id)
        if user.role_id == new_role.id:
            return user
        self._ensure_not_last_active_admin(user)
        user.role_id = new_role.id
        return self.repository.update(user)

    def set_active(self, user: User, is_active: bool) -> User:
        if user.is_active == is_active:
            return user
        if not is_active:
            self._ensure_not_last_active_admin(user)
            return self.repository.deactivate(user)
        return self.repository.activate(user)

    def _ensure_not_last_active_admin(self, user: User) -> None:
        if (user.is_active and user.role is not None
                and user.role.role_name == "Admin"
                and self.repository.count_active_by_role(user.role_id) <= 1):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="The last active Admin cannot be demoted or deactivated.",
            )

    def update_password(self, user: User, password: str) -> User:
        return self.repository.update_password(user, hash_password(password))

    def delete_user(self, user: User) -> None:
        self.set_active(user, False)
