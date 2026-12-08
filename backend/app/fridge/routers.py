from fastapi import FastAPI, APIRouter, Response, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from models import FridgeBase
from db.database import SessionDep

fridge_router = APIRouter(prefix="/fridge", tags=["Fridge"])

@fridge_router.get("", response_model=list[CustomerRead])
def list_customers(session: SessionDep):
    return session.exec(select(Customer).order_by(Customer.id)).all()

@fridge_router.post("/", response_model=FridgeBase, status_code=status.HTTP_201_CREATED)
def create_user(fridge_data: FridgeBase):
    return fridge_data.update_fridge(fridge_data)

