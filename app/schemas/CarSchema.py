from pydantic import BaseModel
from typing import Optional

class CarCreate(BaseModel):
    marca: str
    modelo: str
    owner_id: Optional[int] = None


class CarResponse(BaseModel):
    id: int
    marca: str
    modelo: str
    owner_id: int | None = None

    model_config = {"from_attributes": True}

class CarUpdate(BaseModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None