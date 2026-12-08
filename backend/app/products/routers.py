from fastapi import APIRouter, status
from db.database import SessionDep
from app.products import services
from app.products.schemas import ProductRead,ProductBase

router = APIRouter(tags=["product"])

@router.get("/fridges/{fridge_id}/products", response_model=list[ProductRead])
def list_products(fridge_id: int, session: SessionDep):
    return services.get_products_of_fridge(session,fridge_id)

@router.post("/fridges/{fridge_id}/products", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def add_product(fridge_id: int, data: ProductBase, session: SessionDep):
    return services.create_product(session, fridge_id, data)