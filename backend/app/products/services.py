from sqlmodel import select, Session
from app.products.schemas import Product, ProductBase

def get_products_of_fridge(session: Session, fridge_id: int):
    statement = (
        select(Product)
        .where(Product.fridge_id == fridge_id)
        .order_by(Product.expiry_date)
    )
    return session.exec(statement).all()

def create_product(session: Session, fridge_id: int, data: ProductBase):
    product = Product(**data.model_dump(), fridge_id=fridge_id)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product