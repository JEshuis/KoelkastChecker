from fastapi import FastAPI
from datetime import date

fridge = {
    1: {"id": 1, "name": "Ei", "expiry_date": date(2026, 12, 26)},
    2: {"id": 2, "name": "Melk", "expiry_date":date(2027, 1, 20)},
    3: {"id": 2, "name": "Kaas", "expiry_date": date(2027, 12, 5)},
}

app = FastAPI(title="Backend")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/items")
def create_item(item: Item):
    return {"message": "Item created", "data": item}
g