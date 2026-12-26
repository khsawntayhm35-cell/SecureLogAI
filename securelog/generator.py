import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import uuid
def generate_logs(num_users=50, days=14):

    users = [f"user{i}" for i in range(1, num_users + 1)]

    countries = ["Jordan", "USA", "UK", "Germany", "UAE"]

    user_countries = {
        user: random.choice(countries)
        for user in users
    }

    results = []

    start_date = datetime.now() - timedelta(days=days)

    for _ in range(1000):

        user = random.choice(users)

        timestamp = start_date + timedelta(
            seconds=random.randint(0, days * 86400)
        )

        ip = f"192.0.2.{random.randint(1, 254)}"

        country = user_countries[user]

        outcome = random.choice(["success", "failure"])

        results.append({
            "event_id": str(uuid.uuid4()),
            "timestamp_utc": timestamp,
            "account": user,
            "source_ip": ip,
            "country": country,
            "outcome": outcome
        })

    return pd.DataFrame(results)
def generate_brute_force(user, start_date):

    attack_logs = []

    attacker_ip = "198.51.100.25"

    for i in range(30):

        timestamp = start_date + timedelta(seconds=i * 5)

        attack_logs.append({
            "event_id": str(uuid.uuid4()),
            "timestamp_utc": timestamp,
            "account": user,
            "source_ip": attacker_ip,
            "country": "Unknown",
            "outcome": "failure"
        })

    return attack_logs


def generate_password_spraying(users, start_date):

    attack_logs = []

    attacker_ip = "203.0.113.50"

    for user in users:

        timestamp = start_date + timedelta(
            seconds=random.randint(0, 300)
        )

        attack_logs.append({
            "event_id": str(uuid.uuid4()),
            "timestamp_utc": timestamp,
            "account": user,
            "source_ip": attacker_ip,
            "country": "Unknown",
            "outcome": "failure"
        })

    return attack_logs

def generate_impossible_travel(user, start_date):

    attack_logs = []

    locations = [
        ("Jordan", "192.0.2.10"),
        ("USA", "192.0.2.20")
    ]

    for i, (country, ip) in enumerate(locations):

        timestamp = start_date + timedelta(minutes=i)

        attack_logs.append({
            "event_id": str(uuid.uuid4()),
            "timestamp_utc": timestamp,
            "account": user,
            "source_ip": ip,
            "country": country,
            "outcome": "success"
        })

    return attack_logs

def generate_all_logs():

    normal_logs = generate_logs()

    start_date = datetime.now()

    brute_force_logs = generate_brute_force(
        "user1", start_date
    )

    spraying_logs = generate_password_spraying(
        ["user2", "user3", "user4", "user5", "user6"],
        start_date
    )

    travel_logs = generate_impossible_travel(
        "user7", start_date
    )

    all_logs = normal_logs.to_dict("records")

    all_logs.extend(brute_force_logs)
    all_logs.extend(spraying_logs)
    all_logs.extend(travel_logs)

    return pd.DataFrame(all_logs)
def save_logs(filename="auth_logs.csv"):

    df = generate_all_logs()

    df.to_csv(filename, index=False)

    print(f"Successfully saved {len(df)} logs to {filename}")

