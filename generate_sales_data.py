import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()
random.seed(42)
np.random.seed(42)

def generate_sales_data(n=500):
    products = ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"]
    regions  = ["North", "South", "East", "West"]

    data = {
        "order_id":    [fake.uuid4() for _ in range(n)],
        "order_date":  [fake.date_between(start_date="-1y", end_date="today") for _ in range(n)],
        "product":     [random.choice(products) for _ in range(n)],
        "quantity":    [random.randint(1, 10) for _ in range(n)],
        "unit_price":  [round(random.uniform(50, 2000), 2) for _ in range(n)],
        "region":      [random.choice(regions) for _ in range(n)],
        "customer_id": [fake.uuid4() for _ in range(n)],
    }

    df = pd.DataFrame(data)

    # --- Inject realistic mess ---
    null_idx = random.sample(range(n), 30)
    df.loc[null_idx[:15], "unit_price"] = np.nan   # missing prices
    df.loc[null_idx[15:], "region"]     = np.nan   # missing regions

    dup_idx = random.sample(range(n), 20)
    df = pd.concat([df, df.iloc[dup_idx]], ignore_index=True)  # duplicate rows

    df.loc[random.sample(range(len(df)), 10), "order_date"] = "not-a-date"  # bad dates
    df.loc[random.sample(range(len(df)), 5), "quantity"]    = -1            # invalid qty

    df.columns = [c.upper() for c in df.columns]  # inconsistent column casing
    df.to_csv("raw_sales.csv", index=False)
    print(f"Generated {len(df)} rows → raw_sales.csv")

generate_sales_data()
