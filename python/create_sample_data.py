import pandas as pd
import random
from faker import Faker
from pathlib import Path

fake = Faker()

random.seed(42)
Faker.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

cities = ["Toronto", "Mississauga", "Brampton", "Guelph", "Hamilton", "Waterloo", "London"]
categories = ["Music", "Comedy", "Sports", "Nightlife", "Business", "Food", "Culture"]
age_groups = ["18-24", "25-34", "35-44", "45+"]
venue_types = ["Club", "Theatre", "Arena", "Conference Hall", "Restaurant", "Outdoor Space"]

users = []

for i in range(1, 101):
    budget_min = random.choice([10, 15, 20, 25, 30])
    budget_max = budget_min + random.choice([30, 50, 70, 100])

    users.append({
        "user_id": f"U{i:03}",
        "name": fake.first_name(),
        "city": random.choice(cities),
        "age_group": random.choice(age_groups),
        "preferred_category": random.choice(categories),
        "budget_min": budget_min,
        "budget_max": budget_max,
        "signup_date": fake.date_between(start_date="-6M", end_date="today")
    })

users_df = pd.DataFrame(users)

venues = []

for i in range(1, 11):
    city = random.choice(cities)
    capacity = random.choice([100, 150, 250, 400, 600, 1000, 1500])

    venues.append({
        "venue_id": f"V{i:03}",
        "venue_name": fake.company() + " " + random.choice(["Hall", "Centre", "Lounge", "Arena", "Studio"]),
        "city": city,
        "venue_type": random.choice(venue_types),
        "capacity": capacity
    })

venues_df = pd.DataFrame(venues)

event_name_templates = {
    "Music": ["Afrobeats Night", "R&B Live", "Amapiano Party", "Summer Music Fest", "Gospel Live"],
    "Comedy": ["Laugh Out Loud", "Comedy Jam", "Standup Saturday", "Open Mic Comedy"],
    "Sports": ["Basketball Watch Party", "Soccer Fan Night", "Boxing Screening", "Fitness Challenge"],
    "Nightlife": ["Glow Party", "Friday Night Social", "VIP Club Night", "Silent Disco"],
    "Business": ["Startup Mixer", "Networking Brunch", "Entrepreneurship Summit", "Career Growth Night"],
    "Food": ["Taste of the City", "Food Truck Fest", "Wine and Dine", "Jollof Festival"],
    "Culture": ["African Culture Night", "Caribbean Festival", "Art and Fashion Show", "Poetry Evening"]
}

events = []

for i in range(1, 51):
    category = random.choice(categories)
    venue = venues_df.sample(1).iloc[0]
    price = random.choice([10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120])

    events.append({
        "event_id": f"E{i:03}",
        "event_name": random.choice(event_name_templates[category]),
        "category": category,
        "city": venue["city"],
        "venue_id": venue["venue_id"],
        "event_date": fake.date_between(start_date="+1d", end_date="+90d"),
        "price": price,
        "fast_pass_available": random.choice(["Yes", "No"]),
        "total_capacity": venue["capacity"]
    })

events_df = pd.DataFrame(events)

actions = ["viewed", "clicked", "saved", "shared", "ignored", "purchased"]
action_weights = [0.40, 0.20, 0.15, 0.05, 0.10, 0.10]

interactions = []

for i in range(1, 501):
    user = users_df.sample(1).iloc[0]
    event = events_df.sample(1).iloc[0]

    interactions.append({
        "interaction_id": f"I{i:04}",
        "user_id": user["user_id"],
        "event_id": event["event_id"],
        "action": random.choices(actions, weights=action_weights, k=1)[0],
        "timestamp": fake.date_time_between(start_date="-60d", end_date="now")
    })

interactions_df = pd.DataFrame(interactions)

transactions = []

purchased_interactions = interactions_df[interactions_df["action"] == "purchased"].copy()

for i, row in enumerate(purchased_interactions.head(100).itertuples(), start=1):
    event = events_df[events_df["event_id"] == row.event_id].iloc[0]
    quantity = random.choice([1, 1, 1, 2, 2, 3])
    ticket_type = random.choice(["General", "Fast Pass", "VIP"])

    multiplier = 1
    if ticket_type == "Fast Pass":
        multiplier = 1.4
    elif ticket_type == "VIP":
        multiplier = 2

    total_amount = round(event["price"] * quantity * multiplier, 2)

    transactions.append({
        "transaction_id": f"T{i:04}",
        "user_id": row.user_id,
        "event_id": row.event_id,
        "ticket_type": ticket_type,
        "quantity": quantity,
        "total_amount": total_amount,
        "transaction_date": row.timestamp
    })

transactions_df = pd.DataFrame(transactions)

users_df.to_csv(DATA_DIR / "users.csv", index=False)
venues_df.to_csv(DATA_DIR / "venues.csv", index=False)
events_df.to_csv(DATA_DIR / "events.csv", index=False)
interactions_df.to_csv(DATA_DIR / "interactions.csv", index=False)
transactions_df.to_csv(DATA_DIR / "transactions.csv", index=False)

print("Book't sample data created successfully.")
print(f"Users: {len(users_df)}")
print(f"Venues: {len(venues_df)}")
print(f"Events: {len(events_df)}")
print(f"Interactions: {len(interactions_df)}")
print(f"Transactions: {len(transactions_df)}")