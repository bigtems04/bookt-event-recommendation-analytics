import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

events = pd.read_csv(DATA_DIR / "events.csv")
venues = pd.read_csv(DATA_DIR / "venues.csv")
interactions = pd.read_csv(DATA_DIR / "interactions.csv")
transactions = pd.read_csv(DATA_DIR / "transactions.csv")

action_counts = (
    interactions
    .groupby(["event_id", "action"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

for action in ["viewed", "clicked", "saved", "shared", "ignored", "purchased"]:
    if action not in action_counts.columns:
        action_counts[action] = 0

transaction_summary = (
    transactions
    .groupby("event_id")
    .agg(
        tickets_sold=("quantity", "sum"),
        revenue=("total_amount", "sum"),
        transaction_count=("transaction_id", "count")
    )
    .reset_index()
)

event_performance = (
    events
    .merge(venues[["venue_id", "venue_name", "venue_type"]], on="venue_id", how="left")
    .merge(action_counts, on="event_id", how="left")
    .merge(transaction_summary, on="event_id", how="left")
)

numeric_columns = [
    "viewed", "clicked", "saved", "shared", "ignored", "purchased",
    "tickets_sold", "revenue", "transaction_count"
]

for col in numeric_columns:
    event_performance[col] = event_performance[col].fillna(0)

event_performance["engagements"] = (
    event_performance["clicked"]
    + event_performance["saved"]
    + event_performance["shared"]
)

event_performance["conversion_rate"] = (
    event_performance["transaction_count"] / event_performance["viewed"].replace(0, pd.NA)
) * 100

event_performance["conversion_rate"] = event_performance["conversion_rate"].fillna(0).round(2)

event_performance["capacity_sold_percent"] = (
    event_performance["tickets_sold"] / event_performance["total_capacity"]
) * 100

event_performance["capacity_sold_percent"] = event_performance["capacity_sold_percent"].round(2)

def performance_flag(row):
    if row["viewed"] >= 5 and row["conversion_rate"] < 10:
        return "High views, low conversion"
    elif row["engagements"] >= 5 and row["tickets_sold"] == 0:
        return "Interest but no sales"
    elif row["capacity_sold_percent"] >= 70:
        return "Strong seller"
    elif row["viewed"] < 3:
        return "Low visibility"
    else:
        return "Normal"

event_performance["performance_flag"] = event_performance.apply(performance_flag, axis=1)

event_performance = event_performance.sort_values("revenue", ascending=False)

event_performance.to_csv(OUTPUT_DIR / "event_performance.csv", index=False)

category_summary = (
    event_performance
    .groupby("category")
    .agg(
        total_events=("event_id", "count"),
        total_revenue=("revenue", "sum"),
        total_tickets_sold=("tickets_sold", "sum"),
        avg_conversion_rate=("conversion_rate", "mean"),
        total_engagements=("engagements", "sum")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

category_summary["avg_conversion_rate"] = category_summary["avg_conversion_rate"].round(2)

category_summary.to_csv(OUTPUT_DIR / "category_summary.csv", index=False)

print("Book't event performance analysis created successfully.")
print()
print("Top 10 events by revenue:")
print(event_performance[[
    "event_id",
    "event_name",
    "category",
    "city",
    "revenue",
    "tickets_sold",
    "conversion_rate",
    "performance_flag"
]].head(10))

print()
print("Category summary:")
print(category_summary)