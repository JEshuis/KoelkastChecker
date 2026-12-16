from datetime import date, timedelta
from sqlmodel import Session, select, func
from app.trashcan.schemas import TrashcanBase

# Na hoeveel keren word iets high priority (kan nog veranderd worden)
HIGH_PRIORITY_COUNT = 3
HIGH_PRIORITY_DAYS = 30


def get_all_items(session: Session, fridge_id: int | None = None, reason: str | None = None):
    query = select(TrashcanBase)
    if fridge_id is not None:
        query = query.where(TrashcanBase.fridge_id == fridge_id)
    if reason is not None:
        query = query.where(TrashcanBase.reason == reason)
    return session.exec(query).all()


def get_item_by_id(session: Session, item_id: int):
    return session.get(TrashcanBase, item_id)


def add_item_to_trash(session: Session, data: TrashcanBase):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


def delete_item(session: Session, item_id: int) -> bool:
    item = session.get(TrashcanBase, item_id)
    if item is None:
        return False
    session.delete(item)
    session.commit()
    return True


def get_stats(session: Session, days: int = HIGH_PRIORITY_DAYS):
    since = date.today() - timedelta(days=days)
    query = (
        select(TrashcanBase.product_name, func.count())
        .where(TrashcanBase.thrown_at >= since)
        .group_by(TrashcanBase.product_name)
    )
    rows = session.exec(query).all()
    return [{"product_name": name, "times_thrown_away": count} for name, count in rows]


def count_thrown_away(session: Session, product_name: str, days: int = HIGH_PRIORITY_DAYS) -> int:
    since = date.today() - timedelta(days=days)
    query = (
        select(func.count())
        .select_from(TrashcanBase)
        .where(TrashcanBase.product_name == product_name)
        .where(TrashcanBase.thrown_at >= since)
    )
    return session.exec(query).one()


def is_high_priority(session: Session, product_name: str) -> bool:
    return count_thrown_away(session, product_name) >= HIGH_PRIORITY_COUNT