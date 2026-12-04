from datetime import date

from pydantic import BaseModel

class TrashcanBase(BaseModel):
    product_name: str
    category: str
    thrown_at: date
    reason: str
    fridge_id: int
    quantity: int
    expire_date: date

class TrashcanItem(TrashcanBase):
    id: int