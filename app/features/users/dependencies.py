from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.features.users.repository import UserRepository
from app.features.users.service import UserService


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(UserRepository(db))
