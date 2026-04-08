from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas.UserSchema import UserCreate, UserResponse
from app.controllers import UserController
from app.core.Database import get_db
from app.core.Auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

#livre
@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserController.create_user(user, db)


# livre
@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return UserController.get_users(db)


# livre
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = UserController.get_user(user_id, db)

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return user


# autenticada
@router.delete("/{user_id}")
def delete_user(
    user_id: int, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if user_id != current_user.id:
        raise HTTPException(
            status_code=403, 
            detail="Você não tem permissão para deletar outro usuário!"
        )

    success = UserController.delete_user(user_id, db)
    if not success:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    return {"message": "Usuário deletado com sucesso"}