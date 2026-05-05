import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

users = pd.read_csv(DATA_DIR / "users.csv")
events = pd.read_csv(DATA_DIR / "events.csv")
interactions = pd.read_csv(DATA_DIR / "interactions.csv")
transactions = pd.read_csv(DATA_DIR / "transactions.csv")

interaction_details = interactions.merge(
    events[["event_id", "category", "city", "price"]],
    on="event_id",
    how="left"
)

user_action_counts = (
    interactions
    .groupby(["user_id", "action"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

for action in ["viewed", "clicked", "saved", "shared", "ignored", "purchased"]:
    if action not in user_action_counts.columns:
        user_action_counts[action] = 0

user_transactions = (
    transactions
    .groupby("user_id")
    .agg(
        total_spent=("total_amount", "sum"),
        total_tickets_bought=("quantity", "sum"),
        transaction_count=("transaction_id", "count")
    )
    .reset_index()
)

category_interest = (
    interaction_details
    .groupby(["user_id", "category"])
    .size()
    .reset_index(name="category_interactions")
    .sort_values(["user_id", "category_interactions"], ascending=[True, False])
)

top_category = (
    category_interest
    .groupby("user_id")
    .head(1)
    .rename(columns={"category": "top_interest_category"})
    [["user_id", "top_interest_category", "category_interactions"]]
)

user_analytics = (
    users
    .merge(user_action_counts, on="user_id", how="left")
    .merge(user_transactions, on="user_id", how="left")
    .merge(top_category, on="user_id", how="left")
)

numeric_columns = [
    "viewed", "clicked", "saved", "shared", "ignored", "purchased",
    "total_spent", "total_tickets_bought", "transaction_count",
    "category_interactions"
]

for col in numeric_columns:
    user_analytics[col] = user_analytics[col].fillna(0)

user_analytics["engagement_score"] = (
    user_analytics["viewed"] * 1
    + user_analytics["clicked"] * 3
    + user_analytics["saved"] * 5
    + user_analytics["shared"] * 4
    + user_analytics["purchased"] * 10
)

def assign_segment(row):
    if row["total_spent"] >= 200:
        return "High Spender"
    elif row["transaction_count"] >= 2:
        return "Repeat Buyer"
    elif row["saved"] >= 2 and row["transaction_count"] == 0:
        return "Interested but Not Buying"
    elif row["engagement_score"] >= 20 and row["transaction_count"] == 0:
        return "Highly Engaged Prospect"
    elif row["budget_max"] <= 60:
        return "Budget Seeker"
    elif row["preferred_category"] in ["Music", "Nightlife"]:
        return "Social Event Lover"
    else:
        return "General User"

user_analytics["user_segment"] = user_analytics.apply(assign_segment, axis=1)

user_analytics.to_csv(OUTPUT_DIR / "user_analytics.csv", index=False)

segment_summary = (
    user_analytics
    .groupby("user_segment")
    .agg(
        users=("user_id", "count"),
        avg_spent=("total_spent", "mean"),
        total_revenue=("total_spent", "sum"),
        avg_engagement_score=("engagement_score", "mean"),
        total_tickets_bought=("total_tickets_bought", "sum")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

segment_summary["avg_spent"] = segment_summary["avg_spent"].round(2)
segment_summary["avg_engagement_score"] = segment_summary["avg_engagement_score"].round(2)

segment_summary.to_csv(OUTPUT_DIR / "segment_summary.csv", index=False)

print("Book't user analytics and segmentation created successfully.")
print()
print("Top 10 users by engagement score:")
print(user_analytics[[
    "user_id",
    "city",
    "preferred_category",
    "top_interest_category",
    "total_spent",
    "transaction_count",
    "engagement_score",
    "user_segment"
]].sort_values("engagement_score", ascending=False).head(10))

print()
print("Segment summary:")
print(segment_summary)