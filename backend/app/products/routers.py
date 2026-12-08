from fastapi import APIRouter
from db.database import SessionDep
from app.products import services
from app.products.schemas import ProductBase

router = APIRouter(tags=["product"])

@router.get("/fridges/{fridge_id}/products", response_model=list[ProductBase])
def list_products(fridge_id: int, session: SessionDep):
    return services.get_products_of_fridge(session,fridge_id)

