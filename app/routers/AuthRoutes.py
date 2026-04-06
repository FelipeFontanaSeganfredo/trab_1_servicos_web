from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.Security import create_access_token
from app.schemas.AuthSchema import LoginRequest, TokenResponse
from app.controllers import AuthController
from app.core.Database import get_db
from app.models.User import User

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
def login(data: dict, db: Session = Depends(get_db)):
    username = data.get("username")

    print(db.query(User).all()) # debug

    user = db.query(User).filter(User.nome == username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({"sub": str(user.id)})

    return {"access_token": token, "token_type": "bearer"}