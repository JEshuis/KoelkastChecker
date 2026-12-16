from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from db.database import create_db_and_tables
from app.fridge.routers import fridge_router
from app.products.routers import router as product_router
from app.trashcan.routers import router as trashcan_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="Koelkast Checker", version="1.0.0", lifespan=lifespan)

app.include_router(fridge_router, prefix="/api")
app.include_router(product_router, prefix="/api")
app.include_router(trashcan_router, prefix="/api")

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(status_code=409, content={"detail": "Database integrity conflict"})
