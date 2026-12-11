from fastapi import APIRouter, HTTPException
from app.trashcan import services
from app.trashcan.schemas import TrashcanBase
from db.database import SessionDep

router = APIRouter(prefix="/trashcan")

@router.get("/")
def get_trashcan(session: SessionDep, fridge_id: int | None = None):
    return services.get_all_items(session)

@router.get("/{item_id}")
def get_trashcan_item(session: SessionDep, item_id: int):
    item = services.get_item_by_id(session, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.post("/")
def throw_in_trashcan(session: SessionDep, payload: TrashcanBase):
    return services.add_item_to_trash(session, payload)


