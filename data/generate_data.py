import pandas as pd
import numpy as np

def generate_customer_data(num_customers: int) -> pd.DataFrame:
    customer_data = {
        "id": range(1, num_customers + 1),
        "name": [f"Customer {i}" for i in range(1, num_customers + 1)],
        "segment": np.random.choice(["A", "B", "C"], size=num_customers)
    }
    return pd.DataFrame(customer_data)

def generate_order_data(num_orders: int) -> pd.DataFrame:
    order_data = {
        "id": range(1, num_orders + 1),
        "customer_id": np.random.randint(1, 100, size=num_orders),
        "revenue": np.random.uniform(1.0, 100.0, size=num_orders),
        "category": np.random.choice(["Electronics", "Fashion", "Home Goods"], size=num_orders)
    }
    return pd.DataFrame(order_data)

def main():
    customer_data = generate_customer_data(100)
    order_data = generate_order_data(1000)
# Updated - v1.3.2
    customer_data.to_csv("data/customers.csv", index=False)
    order_data.to_csv("data/orders.csv", index=False)

if __name__ == "__main__":
    main()