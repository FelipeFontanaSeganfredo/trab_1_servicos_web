from app.services import UserService
from app.core.Database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session


def create_user(user, db: Session = Depends(get_db)):
    return UserService.create_user(db, user)


def get_users(db: Session = Depends(get_db)):
    return UserService.get_users(db)


def get_user(user_id: int, db: Session = Depends(get_db)):
    return UserService.get_user(db, user_id)


def delete_user(user_id: int, db: Session = Depends(get_db)):
    return UserService.delete_user(db, user_id)