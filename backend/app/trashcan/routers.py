from fastapi import APIRouter, HTTPException, status
from app.trashcan import services
from app.trashcan.schemas import TrashcanBase
from db.database import SessionDep

router = APIRouter(prefix="/trashcan")

@router.get("/")
def get_trashcan(session: SessionDep, fridge_id: int | None = None, reason: str | None = None):
    return services.get_all_items(session, fridge_id, reason)


@router.get("/stats")
def get_trashcan_stats(session: SessionDep, days: int = services.HIGH_PRIORITY_DAYS):
    return services.get_stats(session, days)


@router.get("/priority/{product_name}")
def check_priority(session: SessionDep, product_name: str):
    return {
        "product_name": product_name,
        "times_thrown_away": services.count_thrown_away(session, product_name),
        "high_priority": services.is_high_priority(session, product_name),
    }

@router.get("/{item_id}")
def get_trashcan_item(session: SessionDep, item_id: int):
    item = services.get_item_by_id(session, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/", status_code=status.HTTP_201_CREATED)
def throw_in_trashcan(session: SessionDep, payload: TrashcanBase):
    return services.add_item_to_trash(session, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trashcan_item(session: SessionDep, item_id: int):
    if not services.delete_item(session, item_id):
        raise HTTPException(status_code=404, detail="Item not found")