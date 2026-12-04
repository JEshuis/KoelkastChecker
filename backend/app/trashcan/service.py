from app.trashcan import models
from app.trashcan.schemas import TrashcanBase, TrashcanItem

def get_all_items():
    return models.trashcan

def get_item_by_id(item_id):
    for item in models.trashcan:
        if item.id == item_id:
            return item
    return None

def add_item(data):
    item = TrashcanItem(id=models.next_id, **data.model_dump())
    models.trashcan.append(item)
    models.next_id += 1
    return item