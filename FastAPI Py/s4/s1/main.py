from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": "Không tìm thấy sản phẩm"}
    )
