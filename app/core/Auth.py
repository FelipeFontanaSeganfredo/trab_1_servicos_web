from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.core.Security import SECRET_KEY, ALGORITHM
from app.core.Database import get_db
from app.repositories.UserRepository import get_user_by_id

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Token inválido")

        user = get_user_by_id(db, user_id)

        if not user:
            raise HTTPException(status_code=401, detail="Usuário não existe")

        return user

    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")