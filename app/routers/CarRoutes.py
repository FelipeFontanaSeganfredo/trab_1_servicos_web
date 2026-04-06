from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas.CarSchema import CarCreate, CarResponse
from app.controllers import CarController
from app.core.Database import get_db

router = APIRouter(prefix="/cars", tags=["Cars"])


@router.post("/", response_model=CarResponse)
def create_car(car: CarCreate, db: Session = Depends(get_db)):
    return CarController.create_car(car, db)


@router.get("/", response_model=List[CarResponse])
def get_cars(db: Session = Depends(get_db)):
    return CarController.get_cars(db)


@router.get("/{car_id}", response_model=CarResponse)
def get_car(car_id: int, db: Session = Depends(get_db)):
    car = CarController.get_car(car_id, db)

    if not car:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    return car


@router.delete("/{car_id}")
def delete_car(car_id: int, db: Session = Depends(get_db)):
    success = CarController.delete_car(car_id, db)

    if not success:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    return {"message": "Carro deletado"}