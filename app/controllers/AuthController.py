from sqlalchemy.orm import Session

from app.services import AuthService


def login(db: Session, username: str):
    return AuthService.login(db, username)