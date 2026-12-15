from datetime import date
from sqlmodel import Field, SQLModel


class ProductBase(SQLModel):          # wat de gebruiker instuurt (geen tabel!)
    name: str
    quantity: int = Field(gt=0)
    expiry_date: date


class Product(ProductBase, table=True):   # de echte tabel
    id: int | None = Field(default=None, primary_key=True)
    fridge_id: int = Field(foreign_key="fridge.id")
    added_at: date = Field(default_factory=date.today)


class ProductRead(ProductBase):       # wat de API teruggeeft
    id: int
    fridge_id: int
    added_at: date