import os
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, APIRouter, status
from schemas import FridgeBase

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
app = FastAPI(title="Backend")
router = APIRouter(prefix="/fridge", tags=["Fridge"])


@router.post("/", response_model=FridgeBase, status_code=status.HTTP_201_CREATED)
def create_user(fridge_data: FridgeBase):
    return fridge_data.update_fridge(fridge_data)

