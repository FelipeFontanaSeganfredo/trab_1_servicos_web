from sqlalchemy.orm import Session
from app.models.Car import Car

def create(db: Session, car_data):
    car = Car(**car_data.model_dump())
    db.add(car)
    db.commit()
    db.refresh(car)
    return car


def get_all(db: Session):
    return db.query(Car).all()


def get_by_id(db: Session, car_id: int):
    return db.query(Car).filter(Car.id == car_id).first()


def delete(db: Session, car_id: int):
    car = get_by_id(db, user_id)

    if not user:
        return False

    db.delete(user)
    db.commit()
    return True