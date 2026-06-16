import unittest
from pos_logic import calculate_total

class TestHighlandsPOS(unittest.TestCase):
    def test_calculate_total(self):
        mock_order = [
            {"price": 35000, "quantity": 2},
            {"price": 55000, "quantity": 1}
        ]
        self.assertEqual(calculate_total(mock_order), 125000)

if __name__ == '__main__':
    unittest.main()