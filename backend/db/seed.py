from sqlmodel import SQLModel, Session, select
from datetime import date, timedelta
from app.fridge.schemas import FridgeBase
from db.database import engine
from app.products.schemas import Product
from app.trashcan.schemas import TrashcanItem

def seed_fridges() -> None:
    today = date.today()

    fridges = [
        FridgeBase(
            name="Hoofdkoelkast",
            location="Keuken",
            expiry_warning_day=today + timedelta(days=3),
        )
    ]

    with Session(engine) as session:
        if session.exec(select(FridgeBase)).first() is not None:
            return
        session.add_all(fridges)
        session.commit()

def seed_products() -> None:
    today = date.today()

    with Session(engine) as session:
        if session.exec(select(Product)).first() is not None:
            return

        # Look up the real ids instead of hardcoding 1, 2, 3
        fridges = {f.name: f.fridgeID for f in session.exec(select(FridgeBase)).all()}
        main = fridges["Hoofdkoelkast"]
        freezer = fridges["Vriezer"]
        garage = fridges["Bijzetkoelkast"]

        products = [
            Product(fridge_id=main, name="Melk", quantity=2, expiry_date=today + timedelta(days=2)),
            Product(fridge_id=main, name="Kaas", quantity=1, expiry_date=today + timedelta(days=14)),
            Product(fridge_id=main, name="Yoghurt", quantity=3, expiry_date=today + timedelta(days=5)),
            Product(fridge_id=main, name="Eieren", quantity=10, expiry_date=today + timedelta(days=9)),
            Product(fridge_id=main, name="Gehakt", quantity=1, expiry_date=today - timedelta(days=1)),  # already expired
            Product(fridge_id=freezer, name="Diepvriespizza", quantity=2, expiry_date=today + timedelta(days=120)),
            Product(fridge_id=freezer, name="Doperwten", quantity=1, expiry_date=today + timedelta(days=200)),
            Product(fridge_id=garage, name="Cola", quantity=12, expiry_date=today + timedelta(days=60)),
            Product(fridge_id=garage, name="Bier", quantity=6, expiry_date=today + timedelta(days=90)),
        ]

        session.add_all(products)
        session.commit()


def seed_trashcan() -> None:
    today = date.today()

    with Session(engine) as session:
        if session.exec(select(TrashcanItem)).first() is not None:
            return

        fridges = {f.name: f.fridgeID for f in session.exec(select(FridgeBase)).all()}
        main = fridges["Hoofdkoelkast"]
        garage = fridges["Bijzetkoelkast"]

        items = [
            TrashcanItem(fridge_id=main, product_name="Sla", category="Groente", quantity=1,
                         expire_date=today - timedelta(days=4), reason="expired", thrown_at=today - timedelta(days=3)),
            TrashcanItem(fridge_id=main, product_name="Kipfilet", category="Vlees", quantity=2,
                         expire_date=today - timedelta(days=2), reason="spoiled", thrown_at=today - timedelta(days=2)),
            TrashcanItem(fridge_id=main, product_name="Brood", category="Bakkerij", quantity=1,
                         expire_date=today - timedelta(days=10), reason="expired", thrown_at=today - timedelta(days=9)),
            TrashcanItem(fridge_id=garage, product_name="Appelsap", category="Drank", quantity=3,
                         expire_date=today - timedelta(days=20), reason="expired", thrown_at=today - timedelta(days=18)),
            TrashcanItem(fridge_id=main, product_name="Pasta saus", category="Saus", quantity=1,
                         expire_date=today + timedelta(days=5), reason="consumed", thrown_at=today - timedelta(days=1)),
        ]

        session.add_all(items)
        session.commit()


SQLModel.metadata.create_all(engine)
seed_fridges()
seed_products()
seed_trashcan()