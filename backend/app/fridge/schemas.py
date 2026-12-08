from datetime import date
from sqlmodel import Field, SQLModel

class FridgeBase(SQLModel, table=True):
    fridgeID: int | None = Field(default=None, primary_key=True)
    name: str
    location: str
    expiry_warning_day: date


#
# @app.get("/fridge")
# def list_items():
#     with psycopg.connect(DATABASE_URL) as conn:
#         rows = conn.execute(
#             "SELECT id, name, quantity, expiry_date FROM fridge ORDER BY expiry_date"
#         ).fetchall()
#
#     return [
#         {"id": r[0], "name": r[1], "quantity": r[2], "expiry_date": r[3]}
#         for r in rows
#     ]


# @app.post("/fridge")
# def add_item(item: FridgeItemIn):
#     with psycopg.connect(DATABASE_URL) as conn:
#         row = conn.execute(
#             "INSERT INTO fridge (name, quantity, expiry_date) VALUES (%s, %s, %s) "
#             "RETURNING id, name, quantity, expiry_date",
#             (item.name, item.quantity, item.expiry_date),
#         ).fetchone()
#         conn.commit()
#
#     return {"id": row[0], "name": row[1], "quantity": row[2], "expiry_date": row[3]}