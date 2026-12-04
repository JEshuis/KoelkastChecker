class ProductIn(BaseModel):      # wat binnenkomt
    name: str
    quantity: int = Field(gt=0)
    expiry_date: date

class ProductOut(ProductIn):     # wat teruggaat
    id: int
    fridge_id: int