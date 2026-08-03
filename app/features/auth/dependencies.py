from fastapi import Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.features.auth.service import AuthService


def get_auth_service(
    db: Session = Depends(get_db),
) -> AuthService:

    return AuthService(db)