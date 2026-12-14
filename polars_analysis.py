
import polars as pl
import time

SID = 2026201219

start = time.perf_counter()

customers = pl.scan_csv("customers_clean.csv")
orders = pl.scan_csv("orders_clean.csv")

merged = orders.join(
    customers,
    on="customer_id",
    how="left",
    validate="m:1"
)

result = (
    merged
    .filter(pl.col("status").str.to_lowercase() == "completed")
    .with_columns(
        pl.col("order_date").str.to_date("%Y-%m-%d").alias("date")
    )
    .with_columns(
        pl.col("date").dt.month().alias("month")
    )
    .group_by(["city", "month"])
    .agg(pl.col("amount").sum())
    .sort(["city", "month"])
)

print(result.explain())
output = result.collect()
print(output)

print("Polars time:", time.perf_counter() - start)
