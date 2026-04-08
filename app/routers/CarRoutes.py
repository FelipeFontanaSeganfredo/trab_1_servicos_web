from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas.CarSchema import CarCreate, CarResponse, CarUpdate
from app.controllers import CarController
from app.core.Database import get_db
from app.core.Auth import get_current_user

router = APIRouter(prefix="/cars", tags=["Cars"])


@router.post("/", response_model=CarResponse)
def create_car(
    car: CarCreate, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user) # pega o usuário logado
):
    #injeta no car, o id
    car.owner_id = current_user.id 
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
def delete_car(
    car_id: int, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user) # 401/403 antes do 404
):
    success = CarController.delete_car(car_id, db)
    if not success:
        raise HTTPException(status_code=404, detail="Carro não encontrado")
    return {"message": "Carro deletado"}

@router.put("/{car_id}", response_model=CarResponse)
def update_car(
    car_id: int, 
    car_data: CarUpdate, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    car = CarController.update_car(car_id, car_data, db, current_user.id)
    if not car:
        raise HTTPException(status_code=404, detail="Carro não encontrado ou sem permissão")
    return car