from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

# Các trạng thái hợp lệ
VALID_STATUSES = {"pending", "paid", "cancelled"}

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # Kiểm tra trạng thái hợp lệ
    if status not in VALID_STATUSES:
        return JSONResponse(
            status_code=400,
            content={"message": "Trạng thái đơn hàng không hợp lệ"}
        )
    
    # Lọc đơn hàng theo trạng thái
    filtered_orders = [order for order in orders if order["status"] == status]
    return filtered_orders
