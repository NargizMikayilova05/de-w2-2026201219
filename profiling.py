
import pandas as pd

SID = 2026201219

customers = pd.read_json(
    f"customers_{SID}.jsonl", lines=True
)

orders = pd.read_csv(
    f"orders_{SID}.csv"
)

print("CUSTOMERS:", customers.shape)
print(customers.info())
print(customers.isna().sum())
print(customers["city"].value_counts())

print("\nORDERS:", orders.shape)
print(orders.info())
print(orders.isna().sum())
print(orders["status"].value_counts())
print(orders["amount"].value_counts())
print("Customer duplicates:", customers.duplicated().sum())
print("Order duplicates:", orders.duplicated().sum())
