import unittest
from main import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):
    def test_calculate_financials(self):
        # Case 1: Không đạt ngưỡng chiết khấu
        d1 = [{'old_index': 0, 'new_index': 1000}]
        cons1, disc1, cost1 = calculate_energy_financials(d1)
        self.assertEqual(cons1, 1000)
        self.assertEqual(disc1, 0)
        self.assertEqual(cost1, 3000000)

        # Case 2: Đạt ngưỡng chiết khấu (>= 50,000)
        d2 = [{'old_index': 0, 'new_index': 60000}]
        cons2, disc2, cost2 = calculate_energy_financials(d2)
        self.assertEqual(cons2, 60000)
        self.assertEqual(disc2, 3)
        self.assertEqual(cost2, 174600000)

if __name__ == '__main__':
    unittest.main()