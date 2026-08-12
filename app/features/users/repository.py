from sqlalchemy import select
from sqlalchemy.orm import Session
from app.features.users.models import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    # Read
    # ==========================================

    def get_by_id(
        self,
        user_id: int,
    ) -> User | None:

        stmt = select(User).where(
            User.id == user_id
        )

        return self.db.scalar(stmt)

    def get_by_phone(
        self,
        phone_number: str,
    ) -> User | None:

        stmt = select(User).where(
            User.phone_number == phone_number
        )

        return self.db.scalar(stmt)

    #def get_by_email(
    #    self,
    #    email: str,
    #) -> User | None:
    #    stmt = select(User).where(
    #        User.email == email)
    #    return self.db.scalar(stmt)

    def exists_phone(
        self,
        phone_number: str,
    ) -> bool:

        return self.get_by_phone(phone_number) is not None

    # Create
    # ==========================================

    def create(
        self,
        user: User,
    ) -> User:

        self.db.add(user)

        self.db.commit()

        self.db.refresh(user)

        return user

    # Update
    # ==========================================

    def update(
        self,
        user: User,
    ) -> User:

        self.db.commit()

        self.db.refresh(user)

        return user

    def update_password(
        self,
        user: User,
        password_hash: str,
    ) -> User:

        user.password_hash = password_hash

        self.db.commit()

        self.db.refresh(user)

        return user

    # Delete
    # ==========================================

    def delete(
        self,
        user: User,
    ) -> None:

        self.db.delete(user)

        self.db.commit()

