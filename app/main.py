from fastapi import FastAPI
from app.core.Database import Base, engine

from app.routers import UsersRoutes, CarRoutes, AuthRoutes

app = FastAPI(title="API Venda de Carros")

Base.metadata.create_all(bind=engine)

app.include_router(UsersRoutes.router)

app.include_router(CarRoutes.router)

app.include_router(AuthRoutes.router)

@app.get("/")
def root():
    return {"message": "API rodando"}