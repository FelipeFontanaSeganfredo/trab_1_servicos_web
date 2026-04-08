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
    car = get_by_id(db, car_id) # Corrigido de user_id
    if not car:
        return False
    db.delete(car) # Corrigido de user
    db.commit()
    return True

def update(db: Session, car_id: int, car_data_dict: dict, owner_id: int):
    query = db.query(Car).filter(Car.id == car_id, Car.owner_id == owner_id)
    db_car = query.first()
    if db_car:
        update_data = {k: v for k, v in car_data_dict.items() if v is not None}
        query.update(update_data, synchronize_session=False)
        db.commit()
        db.refresh(db_car)
    return db_car
