
import pandas as pd
import json

SID = 2026201219

customers = pd.read_json(
    f"customers_{SID}.jsonl", lines=True
)

orders = pd.read_csv(
    f"orders_{SID}.csv"
)

log = []

def record(name, before, after, reason):
    log.append({
        "addım": name,
        "əvvəl_sətir": before,
        "sonra_sətir": after,
        "səbəb": reason
    })

# Customers cleaning
before = len(customers)
customers = customers.drop_duplicates()
record("Customer duplicates", before, len(customers),
       "Exact duplicate rows removed")

customers["city"] = customers["city"].str.strip().str.lower()

city_map = {
    "baku": "Bakı",
    "baki": "Bakı",
    "bakı": "Bakı",
    "ganja": "Gəncə",
    "gence": "Gəncə",
    "gəncə": "Gəncə",
    "sumgait": "Sumqayıt",
    "sumqayıt": "Sumqayıt",
    "lankaran": "Lənkəran",
    "lənkəran": "Lənkəran"
}

customers["city"] = customers["city"].map(city_map)

# Orders cleaning
before = len(orders)
orders = orders.drop_duplicates()
record("Order duplicates", before, len(orders),
       "Exact duplicate rows removed")

orders["amount"] = pd.to_numeric(
    orders["amount"], errors="coerce"
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    format="%d.%m.%Y",
    errors="coerce"
)

before = len(orders)
orders = orders[
    (orders["amount"] >= 0) &
    (orders["amount"] <= orders["amount"].quantile(0.99))
].copy()

record("Invalid and extreme amounts", before, len(orders),
       "Negative and upper 1 percent amounts excluded")

before = len(orders)
orders = orders[
    orders["order_date"].notna() &
    (orders["order_date"] <= pd.Timestamp("2026-12-31"))
].copy()

record("Invalid dates", before, len(orders),
       "Invalid and future dates excluded")

customers.to_csv("customers_clean.csv", index=False)
orders.to_csv("orders_clean.csv", index=False)

pd.DataFrame(log).to_csv("cleaning_log.csv", index=False)

print("Cleaning completed!")
print(pd.DataFrame(log))
print("Customers:", len(customers))
print("Orders:", len(orders))
