from fastapi import APIRouter, HTTPException
from app.trashcan import service

router = APIRouter(prefix="/trashcan")

@router.get("/")
def get_trashcan():
    return service.get_all_items()

@router.get("/{item_id}")
def get_trashcan_item(item_id: int):
    item = service.get_item_by_id(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

#for main:
#from trashcan.router import router as trashcan_router
#app.include_router(trashcan_router)