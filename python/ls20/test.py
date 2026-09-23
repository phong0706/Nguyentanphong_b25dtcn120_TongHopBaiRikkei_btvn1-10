import unittest
from main import calculate_total_revenue

class TestTicketing(unittest.TestCase):

    def test_mixed_tickets(self):
        tickets = [
            {"ticket_id": "T01", "price": 500.0, "status": "Booked"},
            {"ticket_id": "T02", "price": 300.0, "status": "Cancelled"},
            {"ticket_id": "T03", "price": 500.0, "status": "Booked"}
        ]
        self.assertEqual(calculate_total_revenue(tickets), 1000.0)

    def test_empty_tickets(self):
        self.assertEqual(calculate_total_revenue([]), 0.0)


if __name__ == "__main__":
    unittest.main()