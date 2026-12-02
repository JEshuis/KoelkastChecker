import os
from datetime import date
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel


load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
app = FastAPI(title="Backend")

class FridgeItemIn(BaseModel):
    name: str
    expiry_date: date
    quantity: int


@app.get("/health")
def health():
    return {"status": "ok"}

# get request hiernaar aanpassen zodat de DB connectie gemaakt wordt?

# @app.get("/fridge")
# def list_items():
#     with psycopg.connect(DATABASE_URL) as conn:
#         rows = conn.execute(
#             "SELECT id, name, expiry_date FROM fridge ORDER BY expiry_date"
#         ).fetchall()
#
#     return [{"id": r[0], "name": r[1], "expiry_date": r[2]} for r in rows]

@app.post("/fridge")
def add_item(item: FridgeItemIn):
    with psycopg.connect(DATABASE_URL) as conn:
        row = conn.execute(
            "INSERT INTO fridge (name, quantity, expiry_date) VALUES (%s, %s, %s) "
            "RETURNING id, name, quantity, expiry_date",
            (item.name, item.quantity, item.expiry_date),
        ).fetchone()
        conn.commit()

    return {"id": row[0], "name": row[1], "quantity": row[2], "expiry_date": row[3]}
