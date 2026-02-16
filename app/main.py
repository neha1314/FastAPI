# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db

from pydantic import BaseModel

# --- Pydantic schema ---
class ItemSchema(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = 0.0

    model_config = {
        "from_attributes": True  # Pydantic v2 replacement for orm_mode
    }

# --- FastAPI app ---
app = FastAPI()

# --- Routes ---
@app.post("/items/", response_model=ItemSchema)
def create_item(item: ItemSchema, db: Session = Depends(get_db)):
    db_item = models.Item(**item.model_dump())  # Use model_dump() for Pydantic v2
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/", response_model=List[ItemSchema])
def list_items(db: Session = Depends(get_db)):
    return db.query(models.Item).all()

@app.get("/items/{name}", response_model=ItemSchema)
def get_item(name: str, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.name == name).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.delete("/items/{name}")
def delete_item(name: str, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.name == name).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item deleted"}
