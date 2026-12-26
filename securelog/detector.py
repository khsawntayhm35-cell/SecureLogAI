import pandas as pd
def detect_suspicious(features):
    alerts = []

    for _, row in features.iterrows():
        account = row["account"]

        # Rule 1: High failed login attempts
        if row["failed_attempts"] >= 5:
            alerts.append({
                "account": account,
                "reason": "High number of failed login attempts",
                "risk": "High"
            })

        # Rule 2: Multiple IP addresses
        if row["unique_ips"] >= 3:
            alerts.append({
                "account": account,
                "reason": "Multiple IP addresses detected",
                "risk": "Medium"
            })

        # Rule 3: Multiple countries
        if row["unique_countries"] > 1:
            alerts.append({
                "account": account,
                "reason": "Logins from multiple countries",
                "risk": "High"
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


def detect_password_spraying(df):
    alerts = []

    df = df.copy()

    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"], utc=True
    )

    for ip, group in df.groupby("source_ip"):

        failures = group[
            group["outcome"] == "failure"
        ].sort_values("timestamp_utc")

        timestamps = failures["timestamp_utc"].tolist()
        accounts = failures["account"].tolist()

        detected = False

        for i in range(len(timestamps)):
            end_time = timestamps[i] + pd.Timedelta(minutes=10)

            targeted_accounts = {
                accounts[j]
                for j in range(i, len(timestamps))
                if timestamps[j] <= end_time
            }

            if len(targeted_accounts) >= 5:
                alerts.append({
                    "source_ip": ip,
                    "reason": "Password Spraying detected: 5 or more accounts within 10 minutes",
                    "risk": "High"
                })
                detected = True
                break

    return alerts
def detect_brute_force(df):
    alerts = []

    df = df.copy()
    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"], utc=True
    )

    for account, group in df.groupby("account"):

        failures = group[
            group["outcome"] == "failure"
        ].sort_values("timestamp_utc")

        timestamps = failures["timestamp_utc"].tolist()

        for i in range(len(timestamps)):
            end_time = timestamps[i] + pd.Timedelta(minutes=10)

            attempts = sum(
                timestamp <= end_time
                for timestamp in timestamps[i:]
            )

            if attempts >= 5:
                alerts.append({
                    "account": account,
                    "reason": "Brute Force detected: 5 or more failed attempts within 10 minutes",
                    "risk": "High"
                })
                break

    return alerts
def detect_impossible_travel(df):
    alerts = []

    df = df.copy()
    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"], utc=True
    )

    for account, group in df.groupby("account"):

        successful_logins = group[
            group["outcome"] == "success"
        ].sort_values("timestamp_utc")

        rows = successful_logins.to_dict("records")

        for i in range(len(rows) - 1):
            first = rows[i]
            second = rows[i + 1]

            time_difference = (
                second["timestamp_utc"] -
                first["timestamp_utc"]
            )

            if (
                first["country"] != second["country"]
                and time_difference <= pd.Timedelta(minutes=60)
            ):
                alerts.append({
                    "account": account,
                    "reason": "Impossible Travel detected: Successful logins from different countries within 60 minutes",
                    "risk": "High"
                })
                break

    return alerts
