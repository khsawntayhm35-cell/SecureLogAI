import pandas as pd


def extract_features(df):

    df = df.copy()

    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        utc=True
    )

    # Count targeted accounts per IP in each 10-minute window
    df["time_window"] = df["timestamp_utc"].dt.floor("10min")

    ip_features = df.groupby(
        ["source_ip", "time_window"]
    )["account"].transform("nunique")

    df["accounts_per_ip"] = ip_features

    features = df.groupby(
        [
            "account",
            pd.Grouper(key="timestamp_utc", freq="10min")
        ]
    ).agg(
        failed_attempts=("outcome", lambda x: (x == "failure").sum()),
        successful_attempts=("outcome", lambda x: (x == "success").sum()),
        unique_ips=("source_ip", "nunique"),
        unique_countries=("country", "nunique"),
        accounts_per_ip=("accounts_per_ip", "max")
    ).reset_index()

    features["off_hours"] = (
        (features["timestamp_utc"].dt.hour < 8) |
        (features["timestamp_utc"].dt.hour >= 18)
    ).astype(int)

    return features
