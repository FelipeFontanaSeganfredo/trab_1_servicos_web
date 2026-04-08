from sqlalchemy.orm import Session
from app.models.User import User

def create(db: Session, user_data):
    user = User(**user_data.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_all(db: Session):
    return db.query(User).all()

def get_user_by_username(db, username: str):
    return db.query(User).filter(User.nome == username).first()

def get_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def delete(db: Session, user_id: int):
    user = get_by_id(db, user_id) 
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True

def update(db: Session, user_id: int, user_data_dict: dict):
    query = db.query(User).filter(User.id == user_id)
    db_user = query.first()
    if db_user:
        update_data = {k: v for k, v in user_data_dict.items() if v is not None}
        query.update(update_data, synchronize_session=False)
        db.commit()
        db.refresh(db_user)
    return db_user