from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.Database import Base, engine, SessionLocal

from app.routers import UsersRoutes, CarRoutes, AuthRoutes

from app.core.Seed import seed_database

app = FastAPI(title="API Venda de Carros")

Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    seed_database(db)
finally:
    db.close()

app.include_router(UsersRoutes.router)

app.include_router(CarRoutes.router)

app.include_router(AuthRoutes.router)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    # Captura erros de rotas (404, 401, etc) e padroniza a saída
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "erro": True,
            "mensagem": exc.detail,
            "path": request.url.path
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    #Captura erros inesperados (500) para manter a API estável.
    return JSONResponse(
        status_code=500,
        content={
            "erro": True,
            "mensagem": "Ocorreu um erro interno no servidor.",
            "detalhes": str(exc)
        }
    )

@app.get("/")
def root():
    return {"message": "API rodando"}