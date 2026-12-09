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


def generate_html_report(alerts):
    total_alerts = len(alerts)

    high_risk = sum(
        1 for alert in alerts
        if alert["risk"] == "High"
    )

    medium_risk = sum(
        1 for alert in alerts
        if alert["risk"] == "Medium"
    )

    environment = Environment(
        loader=FileSystemLoader("templates")
    )

    template = environment.get_template("report.html")

    html = template.render(
        alerts=alerts,
        total_alerts=total_alerts,
        high_risk=high_risk,
        medium_risk=medium_risk
    )

    with open("security_report.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("HTML report generated successfully!")
    print(f"Total alerts: {total_alerts}")
