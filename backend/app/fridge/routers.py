from contextlib import asynccontextmanager

from fastapi import FastAPI, APIRouter, status
from schemas import FridgeBase

app = FastAPI(title="fridge", version="1.0.0", lifespan=lifespan)
fridge_router = APIRouter(prefix="/fridge", tags=["Fridge"])


@fridge_router.post("/", response_model=FridgeBase, status_code=status.HTTP_201_CREATED)
def create_user(fridge_data: FridgeBase):
    return fridge_data.update_fridge(fridge_data)

