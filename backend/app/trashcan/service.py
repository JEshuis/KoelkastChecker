from sqlmodel import Session, select
from app.trashcan.schemas import TrashcanBase

def get_all_items(session: Session):
    return session.exec(select(TrashcanBase)).all()

def get_item_by_id(session: Session, item_id: int):
    item = session.get(TrashcanBase, item_id)
    return item

def add_item_to_trash(session: Session, data: TrashcanBase):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data
