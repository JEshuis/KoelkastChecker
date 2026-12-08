from datetime import date

from pydantic import model_validator
from sqlmodel import Field, SQLModel

class FridgeBase(SQLModel):
    name: str
    location: str
    expiry_warning_day: date

class Fridge(FridgeBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

class FridgeRead(FridgeBase):
    id: int

class FridgeUpdate(SQLModel):
    name: str | None = Field(default=None)
    location: str | None = Field(default=None)
    expiry_warning_day: date | None = None

    @model_validator(mode="after")
    def reject_explicit_nulls(self):
        for field in self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self