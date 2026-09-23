from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field
from typing import List, Optional, Literal

app = FastAPI(title="Logistics Progress Management API")

# Seed Data
carriers = [
    {"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
    {"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
    {"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
]

shipments = [
    {
        "id": 1,
        "carrier_id": 1,
        "order_reference": "ORD-2026-001",
        "total_weight": 4200,
        "dispatch_date": "2026-07-01",
        "shift": "MORNING"
    }
]

carrier_id_counter = 4
shipment_id_counter = 2

# Schemas
class CarrierBase(BaseModel):
    code: str
    name: str = Field(..., min_length=3)
    max_weight_capacity: int = Field(..., gt=0)
    status: Literal["ACTIVE", "INACTIVE", "SUSPENDED"]

class CarrierCreate(CarrierBase):
    pass

class CarrierUpdate(CarrierBase):
    pass

class CarrierResponse(CarrierBase):
    id: int

class ShipmentCreate(BaseModel):
    carrier_id: int
    order_reference: str
    total_weight: int = Field(..., gt=0)
    dispatch_date: str
    shift: Literal["MORNING", "AFTERNOON", "NIGHT"]

class ShipmentResponse(ShipmentCreate):
    id: int


# CARRIER ENDPOINTS

@app.post("/carriers", response_model=CarrierResponse, status_code=status.HTTP_201_CREATED)
def create_carrier(carrier: CarrierCreate):
    global carrier_id_counter
    # Rule: code must be unique
    for c in carriers:
        if c["code"] == carrier.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Carrier code must be unique"
            )
    
    new_carrier = carrier.model_dump()
    new_carrier["id"] = carrier_id_counter
    carrier_id_counter += 1
    
    carriers.append(new_carrier)
    return new_carrier


@app.get("/carriers", response_model=List[CarrierResponse])
def get_carriers(
    keyword: Optional[str] = Query(None),
    status: Optional[Literal["ACTIVE", "INACTIVE", "SUSPENDED"]] = Query(None),
    min_weight: Optional[int] = Query(None)
):
    results = carriers
    
    # Filter by keyword (case-insensitive in code or name)
    if keyword is not None:
        kw = keyword.lower()
        results = [
            c for c in results
            if kw in c["code"].lower() or kw in c["name"].lower()
        ]
        
    # Filter by status
    if status is not None:
        results = [c for c in results if c["status"] == status]
        
    # Filter by min_weight
    if min_weight is not None:
        results = [c for c in results if c["max_weight_capacity"] >= min_weight]
        
    return results


@app.get("/carriers/{carrier_id}", response_model=CarrierResponse)
def get_carrier(carrier_id: int):
    for c in carriers:
        if c["id"] == carrier_id:
            return c
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Carrier not found"
    )


@app.put("/carriers/{carrier_id}", response_model=CarrierResponse)
def update_carrier(carrier_id: int, carrier_update: CarrierUpdate):
    target_carrier = None
    for c in carriers:
        if c["id"] == carrier_id:
            target_carrier = c
            break
            
    if target_carrier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carrier not found"
        )
        
    # Rule: code must be unique (excluding the current carrier being updated)
    for c in carriers:
        if c["code"] == carrier_update.code and c["id"] != carrier_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Carrier code must be unique"
            )
            
    target_carrier.update(carrier_update.model_dump())
    return target_carrier


@app.delete("/carriers/{carrier_id}", response_model=CarrierResponse)
def delete_carrier(carrier_id: int):
    global carriers
    target_idx = -1
    for idx, c in enumerate(carriers):
        if c["id"] == carrier_id:
            target_idx = idx
            break
            
    if target_idx == -1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carrier not found"
        )
        
    deleted = carriers.pop(target_idx)
    return deleted


# SHIPMENT ENDPOINTS

@app.post("/shipments", response_model=ShipmentResponse, status_code=status.HTTP_201_CREATED)
def create_shipment(shipment: ShipmentCreate):
    global shipment_id_counter
    
    # 1. carrier_id must exist in the database
    carrier = None
    for c in carriers:
        if c["id"] == shipment.carrier_id:
            carrier = c
            break
            
    if carrier is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Carrier not found"
        )
        
    # 2. Selected carrier must have status == "ACTIVE"
    if carrier["status"] != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Carrier is not active"
        )
        
    # 3. total_weight must be greater than 0
    if shipment.total_weight <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Total weight must be greater than 0"
        )
        
    # 4. total_weight must not exceed max_weight_capacity of the carrier
    if shipment.total_weight > carrier["max_weight_capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Shipment weight exceeds carrier max capacity"
        )
        
    # 5. A carrier cannot be scheduled on the same dispatch_date and shift
    for s in shipments:
        if (
            s["carrier_id"] == shipment.carrier_id and
            s["dispatch_date"] == shipment.dispatch_date and
            s["shift"] == shipment.shift
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Carrier already scheduled for this date and shift"
            )
            
    new_shipment = shipment.model_dump()
    new_shipment["id"] = shipment_id_counter
    shipment_id_counter += 1
    
    shipments.append(new_shipment)
    return new_shipment


@app.get("/shipments", response_model=List[ShipmentResponse])
def get_shipments():
    return shipments
