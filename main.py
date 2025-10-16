from typing import List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Product Catalog API",
    description="A simple API for managing a product catalog",
)


class Product(BaseModel):
    """Pydantic model describing a product in the catalog."""

    id: int
    name: str
    price: float
    description: Optional[str] = None


# Mock in-memory database
products_db: List[Product] = [
    Product(id=1, name="Laptop", price=999.99, description="High-end gaming laptop"),
    Product(
        id=2, name="Wireless Mouse", price=29.99, description="Ergonomic wireless mouse"
    ),
    Product(id=3, name="Keyboard", price=59.99),
]


@app.get("/products", response_model=List[Product])
async def list_products():
    """Retrieve a list of all products in the catalog."""

    return products_db


@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Retrieve a specific product by its ID.

    Args:
        product_id: numeric ID of the product to return
    """

    for product in products_db:
        if product.id == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


# Optional: allow running directly (useful during development)
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
