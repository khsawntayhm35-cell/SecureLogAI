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

