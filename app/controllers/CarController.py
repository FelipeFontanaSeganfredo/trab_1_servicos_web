from app.services import CarService
from app.core.Database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session


def create_car(car, db: Session = Depends(get_db)):
    return CarService.create_car(db, car)


def get_cars(db: Session = Depends(get_db)):
    return CarService.get_cars(db)


def get_car(car_id: int, db: Session = Depends(get_db)):
    return CarService.get_car(db, car_id)


def delete_car(car_id: int, db: Session = Depends(get_db)):
    return CarService.delete_car(db, car_id)

def update_car(car_id, car_data, db, owner_id):
    return CarService.update_car(db, car_id, car_data, owner_id)