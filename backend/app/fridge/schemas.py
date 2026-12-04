from datetime import date
from pydantic import BaseModel

class FridgeBase(BaseModel):
    fridgeID: int
    name: str
    location: str
    updated_at: date
    expiry_warning_date: date