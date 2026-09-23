from typing import Optional
from fastapi import FastAPI, HTTPException, Query, status

app = FastAPI()

# Danh sách sản phẩm mẫu
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: Optional[str] = Query(None, description="Tìm sản phẩm theo tên (không phân biệt hoa thường)"),
    max_price: Optional[float] = Query(None, description="Lọc sản phẩm có giá nhỏ hơn hoặc bằng giá này")
):
    # Xử lý bẫy dữ liệu: max_price không được âm
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="max_price không được âm"
        )
    
    filtered_products = products
    
    # Lọc theo keyword (không phân biệt chữ hoa, chữ thường)
    if keyword is not None and keyword.strip() != "":
        search_kw = keyword.strip().lower()
        filtered_products = [
            p for p in filtered_products if search_kw in p["name"].lower()
        ]
        
    # Lọc theo max_price
    if max_price is not None:
        filtered_products = [
            p for p in filtered_products if p["price"] <= max_price
        ]
        
    return filtered_products
