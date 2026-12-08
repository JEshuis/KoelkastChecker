from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from app.fridge.models import FridgeBase, Fridge, FridgeRead, FridgeUpdate
from db.database import SessionDep

fridge_router = APIRouter(prefix="/fridges", tags=["Fridges"])

@fridge_router.get("", response_model=list[FridgeRead])
def list_fridge(session: SessionDep):
    return session.exec(select(Fridge).order_by(Fridge.id)).all()

@fridge_router.get("/{fridge_id}", response_model=FridgeRead)
def get_fridge(fridge_id: int, session: SessionDep):
    fridge = session.get(Fridge, fridge_id)
    if fridge is None:
        raise HTTPException(status_code=404, detail="Fridge not found")
    return fridge

@fridge_router.post("", response_model=FridgeRead, status_code=status.HTTP_201_CREATED)
def create_fridge(payload: FridgeBase, session: SessionDep):
    fridge = Fridge.model_validate(payload)
    session.add(fridge)
    session.commit()
    session.refresh(fridge)
    return fridge

@fridge_router.patch("/{fridge_id}", response_model=FridgeRead)
def update_fridge(fridge_id: int, payload: FridgeUpdate, session: SessionDep):
    fridge = session.get(Fridge, fridge_id)
    if fridge is None:
        raise HTTPException(status_code=404, detail="Fridge not found")

    fridge.sqlmodel_update(payload.model_dump(exclude_unset=True))
    session.add(fridge)
    session.commit()
    session.refresh(fridge)
    return fridge

@fridge_router.delete("/{fridge_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_fridge(fridge_id: int, session: SessionDep):
    fridge = session.get(Fridge, fridge_id)
    if fridge is None:
        raise HTTPException(status_code=404, detail="Fridge not found")

    try:
        session.delete(fridge)
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Fridge still contains products. Remove or move them first.")


