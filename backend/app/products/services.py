from sqlmodel import select, Session
from app.products.schemas import ProductBase

def get_products_of_fridge(session: Session, fridge_id: int):
    statement = (
        select(ProductBase)
        .where(ProductBase.fridge_id == fridge_id)
        .order_by(ProductBase.expiry_date)
    )
    return session.exec(statement).all()