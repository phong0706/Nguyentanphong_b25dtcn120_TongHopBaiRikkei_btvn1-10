from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductCreate(BaseModel):
    name: str
    price: float

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    # 1. name không được rỗng
    if not product.name or not product.name.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tên sản phẩm không được rỗng"
        )
    
    # 2. price phải lớn hơn 0
    if product.price <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Giá sản phẩm phải lớn hơn 0"
        )
        
    new_product = {
        "id": max([p["id"] for p in products], default=0) + 1,
        "name": product.name.strip(),
        "price": product.price
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }

@app.get("/products")
def get_products():
    return products

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for i, p in enumerate(products):
        if p["id"] == product_id:
            removed_product = products.pop(i)
            return {
                "message": "Delete product successfully",
                "data": removed_product
            }
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )
