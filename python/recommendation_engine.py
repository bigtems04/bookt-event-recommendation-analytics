import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

users = pd.read_csv(DATA_DIR / "users.csv")
events = pd.read_csv(DATA_DIR / "events.csv")
interactions = pd.read_csv(DATA_DIR / "interactions.csv")

events["event_date"] = pd.to_datetime(events["event_date"])
interactions["timestamp"] = pd.to_datetime(interactions["timestamp"])

today = pd.Timestamp(datetime.today().date())

purchased_events = interactions[interactions["action"] == "purchased"].merge(
    events[["event_id", "category"]],
    on="event_id",
    how="left"
)

saved_or_clicked_events = interactions[
    interactions["action"].isin(["saved", "clicked"])
].merge(
    events[["event_id", "category"]],
    on="event_id",
    how="left"
)

recommendations = []

for _, user in users.iterrows():
    user_id = user["user_id"]

    user_purchased_categories = purchased_events[
        purchased_events["user_id"] == user_id
    ]["category"].dropna().unique().tolist()

    user_interest_categories = saved_or_clicked_events[
        saved_or_clicked_events["user_id"] == user_id
    ]["category"].dropna().unique().tolist()

    for _, event in events.iterrows():
        score = 0
        reasons = []

        if event["category"] == user["preferred_category"]:
            score += 30
            reasons.append("matches preferred category")

        if event["city"] == user["city"]:
            score += 25
            reasons.append("same city")

        if user["budget_min"] <= event["price"] <= user["budget_max"]:
            score += 20
            reasons.append("within budget")

        if event["category"] in user_purchased_categories:
            score += 20
            reasons.append("similar to previous purchase")

        if event["category"] in user_interest_categories:
            score += 15
            reasons.append("similar to saved or clicked event")

        if event["fast_pass_available"] == "Yes":
            score += 5
            reasons.append("fast pass available")

        days_until_event = (event["event_date"] - today).days
        if 0 <= days_until_event <= 30:
            score += 10
            reasons.append("happening soon")

        if score > 0:
            recommendations.append({
                "user_id": user_id,
                "event_id": event["event_id"],
                "event_name": event["event_name"],
                "category": event["category"],
                "city": event["city"],
                "price": event["price"],
                "event_date": event["event_date"].date(),
                "fast_pass_available": event["fast_pass_available"],
                "recommendation_score": score,
                "reason": ", ".join(reasons)
            })

recommendations_df = pd.DataFrame(recommendations)

top_recommendations = (
    recommendations_df
    .sort_values(["user_id", "recommendation_score"], ascending=[True, False])
    .groupby("user_id")
    .head(5)
    .reset_index(drop=True)
)

top_recommendations.to_csv(OUTPUT_DIR / "recommendations.csv", index=False)

print("Book't recommendations created successfully.")
print(f"Total recommendations generated: {len(top_recommendations)}")
print()
print(top_recommendations.head(10))