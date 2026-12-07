from datetime import date
from sqlmodel import Field, SQLModel


class TrashcanItem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    fridge_id: int = Field(foreign_key="fridgebase.fridgeID")
    product_name: str
    category: str
    quantity: int
    expire_date: date
    reason: str
    thrown_at: date

class TrashcanItem(TrashcanBase):
    id: int