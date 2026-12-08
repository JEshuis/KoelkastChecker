from sqlmodel import SQLModel, Session, select
from datetime import date, timedelta
from app.fridge.schemas import FridgeBase
from db.database import engine, create_db_and_tables
from app.products.schemas import ProductBase
from app.trashcan.schemas import TrashcanBase

def seed_fridges() -> None:
    create_db_and_tables()
    today = date.today()

    with Session(engine) as session:
        if session.exec(select(FridgeBase)).first() is not None:
            print("Fridges already seeded, skipping.")
            return

        fridges = [
            FridgeBase(
                name="Hoofdkoelkast",
                location="Keuken",
                expiry_warning_day=today + timedelta(days=3),
            ),
            FridgeBase(
                name="Extra",
                location="Bijkeuken",
                expiry_warning_day=today + timedelta(days=5),
            )
        ]

        session.add_all(fridges)
        session.commit()
        print("Fridge mock data created.")

def seed_products() -> None:
    create_db_and_tables()
    today = date.today()

    with Session(engine) as session:
        if session.exec(select(ProductBase)).first() is not None:
            print("Fridges already seeded, skipping.")
            return
        products = [
            ProductBase(fridge_id=1, name="Melk", quantity=2, expiry_date=today + timedelta(days=2)),
            ProductBase(fridge_id=1, name="Kaas", quantity=1, expiry_date=today + timedelta(days=14)),
            ProductBase(fridge_id=1, name="Yoghurt", quantity=3, expiry_date=today + timedelta(days=5)),
            ProductBase(fridge_id=2, name="Eieren", quantity=10, expiry_date=today + timedelta(days=9)),
            ProductBase(fridge_id=2, name="Gehakt", quantity=1, expiry_date=today - timedelta(days=1)),  # already expired
            ProductBase(fridge_id=1, name="Diepvriespizza", quantity=2, expiry_date=today + timedelta(days=120)),
            ProductBase(fridge_id=2, name="Doperwten", quantity=1, expiry_date=today + timedelta(days=200)),
            ProductBase(fridge_id=1, name="Cola", quantity=12, expiry_date=today + timedelta(days=60)),
            ProductBase(fridge_id=1, name="Bier", quantity=6, expiry_date=today + timedelta(days=90)),
        ]

        session.add_all(products)
        session.commit()
        print("Products mock data created.")

def seed_trashcan() -> None:
    create_db_and_tables()
    today = date.today()

    with Session(engine) as session:
        if session.exec(select(TrashcanBase)).first() is not None:
            print("Fridges already seeded, skipping.")
            return
        items = [
            TrashcanBase(fridge_id=1, product_name="Sla", category="Groente", quantity=1,
                         expire_date=today - timedelta(days=4), reason="expired", thrown_at=today - timedelta(days=3)),
            TrashcanBase(fridge_id=2, product_name="Kipfilet", category="Vlees", quantity=2,
                         expire_date=today - timedelta(days=2), reason="spoiled", thrown_at=today - timedelta(days=2)),
            TrashcanBase(fridge_id=2, product_name="Brood", category="Bakkerij", quantity=1,
                         expire_date=today - timedelta(days=10), reason="expired", thrown_at=today - timedelta(days=9)),
            TrashcanBase(fridge_id=1, product_name="Appelsap", category="Drank", quantity=3,
                         expire_date=today - timedelta(days=20), reason="expired", thrown_at=today - timedelta(days=18)),
            TrashcanBase(fridge_id=1, product_name="Pasta saus", category="Saus", quantity=1,
                         expire_date=today + timedelta(days=5), reason="consumed", thrown_at=today - timedelta(days=1)),
        ]

        session.add_all(items)
        session.commit()
        print("Products mock data created.")

if __name__ == "__main__":
    SQLModel.metadata.create_all(engine)
    seed_fridges()
    seed_products()
    seed_trashcan()