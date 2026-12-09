import pandas as pd
from sklearn.ensemble import IsolationForest


def train_model(features):
    model = IsolationForest(
        contamination=0.1,
        random_state=42
    )

    model.fit(features)

    return model


def detect_anomalies(model, features):
    predictions = model.predict(features)

    alerts = []

    for account, prediction in zip(features.index, predictions):

        if prediction == -1:
            alerts.append({
                "account": account,
                "reason": "Unusual account activity detected by AI",
                "risk": "High"
            })

    return alerts
