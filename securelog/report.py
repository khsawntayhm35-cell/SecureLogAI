import pandas as pd
from jinja2 import Environment, FileSystemLoader


def save_alerts(alerts, filename="alerts.csv"):
    if not alerts:
        print("No alerts to save.")
        return

    df = pd.DataFrame(alerts)
    df.to_csv(filename, index=False)

    print(f"Alerts saved successfully to {filename}")
    print(f"Total alerts: {len(df)}")


def generate_html_report(alerts, metrics):

    total_alerts = len(alerts)

    high_risk = sum(
        1 for alert in alerts
        if alert["risk"] == "High"
    )

    medium_risk = sum(
        1 for alert in alerts
        if alert["risk"] == "Medium"
    )

    # Calculate attack distribution
    attack_types = {
        "Password Spraying": 0,
        "Brute Force": 0,
        "Impossible Travel": 0
    }

    for alert in alerts:
        reason = alert.get("reason", "")

        for attack_type in attack_types:
            if attack_type in reason:
                attack_types[attack_type] += 1

    max_count = max(attack_types.values(), default=0)

    attack_distribution = [
        {
            "name": name,
            "count": count,
            "percentage": round(count / max_count * 100) if max_count else 0
        }
        for name, count in attack_types.items()
    ]

    environment = Environment(
        loader=FileSystemLoader("templates")
    )

    template = environment.get_template("report.html")

    html = template.render(
        alerts=alerts,
        attack_distribution=attack_distribution,
        total_alerts=total_alerts,
        high_risk=high_risk,
        medium_risk=medium_risk,
        accuracy=round(metrics["accuracy"] * 100, 2),
        precision=round(metrics["precision"] * 100, 2),
        recall=round(metrics["recall"] * 100, 2),
        f1_score=round(metrics["f1_score"] * 100, 2)
    )

    with open("security_report.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("HTML report generated successfully!")
    print(f"Total alerts: {total_alerts}")
