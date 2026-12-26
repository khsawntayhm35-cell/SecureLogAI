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

import pandas as pd


def extract_features(df):

    df = df.copy()

    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        utc=True
    )

    df = df.set_index("timestamp_utc")

    features = df.groupby("account").resample("10min").agg(
        failed_attempts=("outcome", lambda x: (x == "failure").sum()),
        successful_attempts=("outcome", lambda x: (x == "success").sum()),
        unique_ips=("source_ip", "nunique"),
        unique_countries=("country", "nunique")
    )

    features = features.reset_index()

    features["off_hours"] = (
        (features["timestamp_utc"].dt.hour < 8) |
        (features["timestamp_utc"].dt.hour >= 18)
    ).astype(int)

    return features
import pandas as pd


def extract_features(df):

    df = df.copy()

    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        utc=True
    )

    features = df.groupby(
        [
            "account",
            pd.Grouper(key="timestamp_utc", freq="10min")
        ]
    ).agg(
        failed_attempts=("outcome", lambda x: (x == "failure").sum()),
        successful_attempts=("outcome", lambda x: (x == "success").sum()),
        unique_ips=("source_ip", "nunique"),
        unique_countries=("country", "nunique")
    ).reset_index()

    features["off_hours"] = (
        (features["timestamp_utc"].dt.hour < 8) |
        (features["timestamp_utc"].dt.hour >= 18)
    ).astype(int)

    return features
