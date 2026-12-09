import pandas as pd


def extract_features(df):
    features = df.groupby("account").agg(
        failed_attempts=("outcome", lambda x: (x == "failure").sum()),
        successful_attempts=("outcome", lambda x: (x == "success").sum()),
        unique_ips=("source_ip", "nunique"),
        unique_countries=("country", "nunique"),
        off_hours=("timestamp_utc", lambda x: ((x.dt.hour < 8) | (x.dt.hour >= 18)).sum())
    )

    return features


def detect_success_after_failures(df):
   def detect_suspicious(features):
    alerts = []

    for account, row in features.iterrows():

        # Rule 1: High failed login attempts
        if row["failed_attempts"] >= 20:
            alerts.append({
                "account": account,
                "reason": "High number of failed login attempts",
                "risk": "High"
            })

        # Rule 2: Many different IP addresses
        if row["unique_ips"] > 20:
            alerts.append({
                "account": account,
                "reason": "High number of different IP addresses",
                "risk": "Medium"
            })

        # Rule 3: Activity outside working hours
        if row["off_hours"] > 20:
            alerts.append({
                "account": account,
                "reason": "High activity outside working hours",
                "risk": "Medium"
            })

    return alerts
def detect_suspicious(features):
    alerts = []

    for account, row in features.iterrows():

        # Rule 1: Failed login attempts
        if row["failed_attempts"] >= 20:
            alerts.append({
                "account": account,
                "reason": "High number of failed login attempts",
                "risk": "High"
            })

        # Rule 2: Multiple IP addresses
        if row["unique_ips"] > 20:
            alerts.append({
                "account": account,
                "reason": "High number of different IP addresses",
                "risk": "Medium"
            })

        # Rule 3: Activity outside working hours
        if row["off_hours"] > 20:
            alerts.append({
                "account": account,
                "reason": "High activity outside working hours",
                "risk": "Medium"
            })

    return alerts


def detect_success_after_failures(df):
    alerts = []

    for account, group in df.groupby("account"):
        group = group.sort_values("timestamp_utc")
        failed_count = 0

        for _, row in group.iterrows():

            if row["outcome"] == "failure":
                failed_count += 1

            elif row["outcome"] == "success" and failed_count >= 20:
                alerts.append({
                    "account": account,
                    "reason": "Successful login after many failed attempts",
                    "risk": "High"
                })
                break

    return alerts
