from fastapi import FastAPI
from datetime import date

app = FastAPI(title="Backend")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/items")
def create_item(item: Item):
    return {"message": "Item created", "data": item}
g