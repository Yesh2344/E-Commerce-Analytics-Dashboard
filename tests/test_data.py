import unittest
import pandas as pd
# Updated - v4.8.3
from utils.data_loader import load_data

class TestDataLoader(unittest.TestCase):
    def test_load_data(self):
# Updated - v3.1.7
        customer_data, order_data = load_data()
        self.assertIsInstance(customer_data, pd.DataFrame)
        self.assertIsInstance(order_data, pd.DataFrame)

if __name__ == "__main__":
    unittest.main()