import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

from securelog.parser import load_logs, validate_logs
from securelog.features import extract_features
from securelog.ml_detector import train_model, detect_anomalies


def run_evaluation():

    df = validate_logs(load_logs("auth_logs.csv"))

    start = df["timestamp_utc"].min()
    train_end = start + pd.Timedelta(days=7)
    test_start = start + pd.Timedelta(days=10)

    train_logs = df[df["timestamp_utc"] < train_end]
    test_logs = df[df["timestamp_utc"] >= test_start].copy()

    print("Training logs:", len(train_logs))
    print("Testing logs:", len(test_logs))

    train_features = extract_features(train_logs)
    test_features = extract_features(test_logs)

    model = train_model(train_features)

    predictions = detect_anomalies(model, test_features)

    test_logs["is_attack"] = (
        test_logs["source_ip"].isin([
            "198.51.100.25",
            "203.0.113.50"
        ])
        |
        (
            (test_logs["account"] == "user7")
            & (test_logs["source_ip"].isin([
                "192.0.2.10",
                "192.0.2.20"
            ]))
            & (test_logs["outcome"] == "success")
        )
    ).astype(int)

    ground_truth = (
        test_logs.groupby([
            "account",
            pd.Grouper(key="timestamp_utc", freq="10min")
        ])["is_attack"]
        .max()
        .reset_index()
    )

    results = ground_truth.merge(
        predictions,
        on=["account", "timestamp_utc"],
        how="left"
    )

    results["prediction"] = results["prediction"].fillna(0).astype(int)

    y_true = results["is_attack"]
    y_pred = results["prediction"]

    print("\nModel Evaluation Results")
    print("------------------------")
    print("Accuracy:", accuracy_score(y_true, y_pred))
    print("Precision:", precision_score(y_true, y_pred, zero_division=0))
    print("Recall:", recall_score(y_true, y_pred, zero_division=0))
    print("F1 Score:", f1_score(y_true, y_pred, zero_division=0))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_true, y_pred))

    results.to_csv("evaluation_results.csv", index=False)

    print("\nResults saved to evaluation_results.csv")
    metrics = {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1_score": f1_score(y_true, y_pred, zero_division=0)
    }

    import json

    with open("evaluation_metrics.json", "w") as file:
        json.dump(metrics, file, indent=4)

    print("Metrics saved to evaluation_metrics.json")

if __name__ == "__main__":
    run_evaluation()
