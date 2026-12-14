
import pandas as pd

customers = pd.read_csv("customers_clean.csv")
orders = pd.read_csv("orders_clean.csv")

merged = orders.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one",
    indicator=True
)

print("Merge results:")
print(merged["_merge"].value_counts())

merged.to_csv("merged.csv", index=False)

completed = merged[
    (merged["status"].str.lower() == "completed") &
    (merged["_merge"] == "both")
].copy()

completed["month"] = pd.to_datetime(
    completed["order_date"]
).dt.month_name()

pivot = completed.pivot_table(
    index="city",
    columns="month",
    values="amount",
    aggfunc="sum",
    fill_value=0
)

pivot.to_csv("city_month_pivot.csv")
print("\nCITY MONTH PIVOT:")
print(pivot)

orders_sorted = orders.sort_values(
    ["customer_id", "order_date"]
)

orders_sorted["order_date"] = pd.to_datetime(
    orders_sorted["order_date"]
)

first_two = orders_sorted.groupby("customer_id")["order_date"].apply(
    lambda x: (x.iloc[1] - x.iloc[0]).days
    if len(x) >= 2 else None
)

print("\nMedian days between first two orders:")
print(first_two.median())

print("\nTop city and month:")
print(
    completed.groupby(["city", "month"])["amount"]
    .sum().sort_values(ascending=False).head(1)
)
