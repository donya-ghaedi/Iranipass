from sqlalchemy import func, select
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

    def get_all(
        self,
        *,
        page: int,
        limit: int,
        phone: str | None = None,
        is_active: bool | None = True,
    ) -> tuple[list[User], int]:
        filters = []
        if phone:
            filters.append(User.phone_number.contains(phone))
        if is_active is not None:
            filters.append(User.is_active == is_active)

        total = self.db.scalar(
            select(func.count(User.id)).where(*filters)
        ) or 0
        stmt = (
            select(User)
            .where(*filters)
            .order_by(User.id)
            .offset((page - 1) * limit)
            .limit(limit)
        )
        return list(self.db.scalars(stmt).all()), total

    def count_active_by_role(self, role_id: int) -> int:
        # Lock the active members until the following role/status update commits,
        # preventing concurrent requests from removing every active Admin.
        return len(
            self.db.scalars(
                select(User.id).where(
                User.role_id == role_id,
                User.is_active.is_(True),
                ).with_for_update()
            ).all()
        )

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

    # Status (soft delete)
    # ==========================================

    def deactivate(
        self,
        user: User,
    ) -> User:
        user.is_active = False
        return self.update(user)

    def activate(self, user: User) -> User:
        user.is_active = True
        return self.update(user)

