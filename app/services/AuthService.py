from fastapi import HTTPException

from app.repositories import UserRepository
from app.core.Security import create_access_token


def login(db, username: str):
    user = UserRepository.get_user_by_username(db, username)

    if not user:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({"sub": user.id})

    return token