import unittest
from fastapi.testclient import TestClient
from main import app, carriers, shipments
import main

class TestLogisticsAPI(unittest.TestCase):
    def setUp(self):
        # Helper to restore initial seed data state before each test run
        carriers.clear()
        carriers.extend([
            {"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
            {"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
            {"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
        ])
        
        shipments.clear()
        shipments.extend([
            {
                "id": 1,
                "carrier_id": 1,
                "order_reference": "ORD-2026-001",
                "total_weight": 4200,
                "dispatch_date": "2026-07-01",
                "shift": "MORNING"
            }
        ])
        
        main.carrier_id_counter = 4
        main.shipment_id_counter = 2
        self.client = TestClient(app)

    def test_get_carriers_seed(self):
        response = self.client.get("/carriers")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 3)
        self.assertEqual(data[0]["code"], "GHN")

    def test_get_carrier_by_id(self):
        # Existing
        response = self.client.get("/carriers/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["code"], "GHN")
        
        # Non-existing
        response = self.client.get("/carriers/999")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Carrier not found")

    def test_create_carrier_success(self):
        payload = {
            "code": "NINJAVAN",
            "name": "Ninja Van",
            "max_weight_capacity": 4000,
            "status": "ACTIVE"
        }
        response = self.client.post("/carriers", json=payload)
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["id"], 4)
        self.assertEqual(data["code"], "NINJAVAN")
        
        # Verify in list
        list_response = self.client.get("/carriers")
        self.assertEqual(len(list_response.json()), 4)

    def test_create_carrier_validation(self):
        # Name too short (< 3)
        payload = {
            "code": "SHORT",
            "name": "NJ",
            "max_weight_capacity": 4000,
            "status": "ACTIVE"
        }
        response = self.client.post("/carriers", json=payload)
        self.assertEqual(response.status_code, 422)
        
        # Max capacity <= 0
        payload = {
            "code": "NEG",
            "name": "Negative Carrier",
            "max_weight_capacity": 0,
            "status": "ACTIVE"
        }
        response = self.client.post("/carriers", json=payload)
        self.assertEqual(response.status_code, 422)

        # Invalid status
        payload = {
            "code": "STATUS",
            "name": "Status Carrier",
            "max_weight_capacity": 1000,
            "status": "INVALID"
        }
        response = self.client.post("/carriers", json=payload)
        self.assertEqual(response.status_code, 422)

    def test_create_carrier_duplicate_code(self):
        payload = {
            "code": "GHN",  # Duplicate code
            "name": "Giao Hang Nhanh 2",
            "max_weight_capacity": 4000,
            "status": "ACTIVE"
        }
        response = self.client.post("/carriers", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Carrier code must be unique")

    def test_update_carrier_success(self):
        payload = {
            "code": "GHN_MODIFIED",
            "name": "GHN Logistics",
            "max_weight_capacity": 6000,
            "status": "ACTIVE"
        }
        response = self.client.put("/carriers/1", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["code"], "GHN_MODIFIED")
        self.assertEqual(data["name"], "GHN Logistics")
        self.assertEqual(data["max_weight_capacity"], 6000)

    def test_update_carrier_duplicate_code(self):
        # Attempting to update GHTK (id 2) to use code "GHN" (used by id 1)
        payload = {
            "code": "GHN",
            "name": "Giao Hang Tiet Kiem Mod",
            "max_weight_capacity": 3000,
            "status": "ACTIVE"
        }
        response = self.client.put("/carriers/2", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Carrier code must be unique")

    def test_delete_carrier(self):
        # Existing
        response = self.client.delete("/carriers/2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["code"], "GHTK")
        
        # Verify it is deleted
        response_get = self.client.get("/carriers/2")
        self.assertEqual(response_get.status_code, 404)
        
        # Non-existing delete
        response_del = self.client.delete("/carriers/999")
        self.assertEqual(response_del.status_code, 404)

    def test_get_carriers_filtering(self):
        # Test criteria 1: keyword (case-insensitive)
        response = self.client.get("/carriers?keyword=giao")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 2)
        codes = [c["code"] for c in data]
        self.assertIn("GHN", codes)
        self.assertIn("GHTK", codes)

        # Test criteria 2: status
        response = self.client.get("/carriers?status=SUSPENDED")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["code"], "VTP")

        # Test criteria 3: min_weight
        response = self.client.get("/carriers?min_weight=4000")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 2)
        codes = [c["code"] for c in data]
        self.assertIn("GHN", codes)
        self.assertIn("VTP", codes)

        # Test criteria 4: combined
        response = self.client.get("/carriers?keyword=Giao&status=ACTIVE&min_weight=4000")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["code"], "GHN")

    def test_get_shipments_seed(self):
        response = self.client.get("/shipments")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["id"], 1)
        self.assertEqual(data[0]["order_reference"], "ORD-2026-001")

    def test_create_shipment_success(self):
        payload = {
            "carrier_id": 1,
            "order_reference": "ORD-2026-002",
            "total_weight": 3500,
            "dispatch_date": "2026-07-02",
            "shift": "AFTERNOON"
        }
        response = self.client.post("/shipments", json=payload)
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["id"], 2)
        self.assertEqual(data["order_reference"], "ORD-2026-002")
        
        # Verify in list
        list_response = self.client.get("/shipments")
        self.assertEqual(len(list_response.json()), 2)

    def test_create_shipment_carrier_not_found(self):
        payload = {
            "carrier_id": 999,
            "order_reference": "ORD-2026-002",
            "total_weight": 3500,
            "dispatch_date": "2026-07-02",
            "shift": "AFTERNOON"
        }
        response = self.client.post("/shipments", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Carrier not found")

    def test_create_shipment_carrier_inactive(self):
        payload = {
            "carrier_id": 3,  # VTP is SUSPENDED
            "order_reference": "ORD-2026-002",
            "total_weight": 3500,
            "dispatch_date": "2026-07-02",
            "shift": "AFTERNOON"
        }
        response = self.client.post("/shipments", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Carrier is not active")

    def test_create_shipment_overweight(self):
        payload = {
            "carrier_id": 2,  # GHTK max weight capacity is 3000
            "order_reference": "ORD-2026-002",
            "total_weight": 3500,  # Exceeds 3000
            "dispatch_date": "2026-07-02",
            "shift": "AFTERNOON"
        }
        response = self.client.post("/shipments", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Shipment weight exceeds carrier max capacity")

    def test_create_shipment_duplicate_schedule(self):
        # Seed already has: carrier_id 1, dispatch_date "2026-07-01", shift "MORNING"
        payload = {
            "carrier_id": 1,
            "order_reference": "ORD-2026-003",
            "total_weight": 1000,
            "dispatch_date": "2026-07-01",
            "shift": "MORNING"
        }
        response = self.client.post("/shipments", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Carrier already scheduled for this date and shift")

if __name__ == "__main__":
    unittest.main()
