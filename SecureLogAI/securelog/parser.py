import pandas as pd
from pathlib import Path
def load_logs(filename):

    file_path = Path(filename)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {filename}")

    df = pd.read_csv(filename)

    return df
def validate_logs(df):

    required_columns = [
        "event_id",
        "timestamp_utc",
        "account",
        "source_ip",
        "country",
        "outcome"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    df = df.dropna(subset=required_columns).copy()

    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        errors="coerce",
        utc=True
    )

    df = df.dropna(subset=["timestamp_utc"])

    df = df[df["outcome"].isin(["success", "failure"])]

    return df
def read_logs_with_errors(filename):

    valid_rows = []
    errors = []

    with open(filename, "r", encoding="utf-8") as file:

        header = file.readline()
        expected_columns = len(header.strip().split(","))

        for line_number, line in enumerate(file, start=2):

            values = line.strip().split(",")

            if len(values) != expected_columns:
                errors.append({
                    "line": line_number,
                    "error": "Incorrect number of columns"
                })
                continue

            valid_rows.append(values)

    return valid_rows, errors
