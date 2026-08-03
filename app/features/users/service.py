from app.features.users.models import User
from app.features.users.repository import UserRepository
from app.features.users.schema import (UserCreate,UserUpdate,)
from app.core.security import hash_password


class UserService:

    def __init__(
        self,
        repository: UserRepository,
    ):
        self.repository = repository

    # Register
    # ======================================================

    def create_user(
        self,
        data: UserCreate,
        role_id: int,
    ) -> User:

        if self.repository.exists_phone(
            data.phone_number
        ):
            raise ValueError(
                "Phone number already exists."
            )

        password_hash = None

        if data.password is not None:
            password_hash = hash_password(
                data.password
            )

        user = User(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            phone_number=data.phone_number,
            password_hash=password_hash,
            role_id=role_id,
        )

        return self.repository.create(user)

    # Read
    # ======================================================

    def get_user(
        self,
        user_id: int,
    ) -> User | None:

        return self.repository.get_by_id(
            user_id
        )

    def get_by_phone(
        self,
        phone_number: str,
    ) -> User | None:

        return self.repository.get_by_phone(
            phone_number
        )

    # Update Profile
    # ======================================================

    def update_profile(
        self,
        user: User,
        data: UserUpdate,
    ) -> User:

        if data.first_name is not None:
            user.first_name = data.first_name

        if data.last_name is not None:
            user.last_name = data.last_name

        if data.email is not None:
            user.email = data.email

        return self.repository.update(user)

    # Change Password
    # ======================================================

    def update_password(
        self,
        user: User,
        password: str,
    ) -> User:

        password_hash = hash_password(
            password
        )

        return self.repository.update_password(
            user,
            password_hash,
        )

    # Delete
    # ======================================================

    def delete_user(
        self,
        user: User,
    ) -> None:

        self.repository.delete(user)

