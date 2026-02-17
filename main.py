from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List

app = FastAPI(title="FastAPI Quickstart Project")

# In-memory database
items = []

# Pydantic Model
class Item(BaseModel):
    id: int
    name: str
    description: str
    price: float
    in_stock: bool = True


# Root endpoint
@app.get("/")
def read_root():
    return {"message": "FastAPI Quickstart Project is running 🚀"}


# Health check endpoint (Bonus)
@app.get("/health")
def health_check():
    return {"status": "API is healthy"}


# Get all items
@app.get("/items", response_model=List[Item])
def get_items():
    return items


# Get single item by ID
@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


# Create new item
@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    for existing_item in items:
        if existing_item.id == item.id:
            raise HTTPException(status_code=400, detail="Item ID already exists")
    items.append(item)
    return item


# Update item
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updated_item: Item):
    for index, item in enumerate(items):
        if item.id == item_id:
            items[index] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")


# Delete item
@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    for index, item in enumerate(items):
        if item.id == item_id:
            items.pop(index)
            return
    raise HTTPException(status_code=404, detail="Item not found")
