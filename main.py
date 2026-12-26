from securelog.parser import load_logs, validate_logs
from securelog.features import extract_features
from securelog.detector import (
    detect_suspicious,
    detect_success_after_failures,
    detect_password_spraying,
    detect_brute_force,
    detect_impossible_travel
)
from securelog.report import save_alerts, generate_html_report
import json

def main():

    print("Starting SecureLogAI...")

    # Step 1: Load logs
    df = load_logs("auth_logs.csv")
    df = validate_logs(df)

    print("Logs loaded:", len(df))
    # Load ML evaluation metrics
    with open("evaluation_metrics.json", "r") as file:
        metrics = json.load(file)
    # Step 2: Extract features
    features = extract_features(df)

    # Step 3: Run detection rules
    alerts = []

    alerts.extend(detect_suspicious(features))
    alerts.extend(detect_success_after_failures(df))
    alerts.extend(detect_password_spraying(df))
    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_impossible_travel(df))

        # Step 4: Remove duplicate alerts
    brute_force_accounts = {
        alert["account"]
        for alert in alerts
        if alert.get("reason", "").startswith("Brute Force detected")
    }

    impossible_travel_accounts = {
        alert["account"]
        for alert in alerts
        if alert.get("reason", "").startswith("Impossible Travel detected")
    }

    alerts = [
        alert for alert in alerts
        if not (
            alert.get("reason") == "High number of failed login attempts"
            and alert.get("account") in brute_force_accounts
        )
        and not (
            alert.get("reason") == "Logins from multiple countries"
            and alert.get("account") in impossible_travel_accounts
        )
    ]

    print("Alerts after deduplication:", len(alerts))

    # Step 5: Save alerts
    save_alerts(alerts)

    # Step 5: Generate HTML report
    generate_html_report(alerts, metrics)

    print("SecureLogAI completed successfully!")


if __name__ == "__main__":
    main()
