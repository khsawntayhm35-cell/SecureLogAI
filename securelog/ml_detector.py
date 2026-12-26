from sklearn.ensemble import IsolationForest


FEATURE_COLUMNS = [
    "failed_attempts",
    "successful_attempts",
    "unique_ips",
    "unique_countries",
    "accounts_per_ip",
    "off_hours"
]


def train_model(features):

    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    model.fit(features[FEATURE_COLUMNS])

    return model


def detect_anomalies(model, features):

    predictions = model.predict(features[FEATURE_COLUMNS])

    results = features[["account", "timestamp_utc"]].copy()

    results["prediction"] = [
        1 if prediction == -1 else 0
        for prediction in predictions
    ]

    return results
