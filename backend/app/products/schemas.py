from datetime import date
from sqlmodel import Field, SQLModel


class ProductBase(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    fridge_id: int = Field(foreign_key="fridgebase.fridgeID")
    name: str
    quantity: int = Field(gt=0)
    expiry_date: date
    added_at: date = Field(default_factory=date.today)