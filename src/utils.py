import pandas as pd


def resample_5min(raw_data):
    """Clean CO₂ readings and average them into 5-minute intervals."""
    data = raw_data[["time", "co2"]].copy()

    # Convert time and CO₂ to the correct data types
    data["time"] = pd.to_datetime(data["time"], utc=True, errors="coerce")
    data["co2"] = pd.to_numeric(data["co2"], errors="coerce")

    # Sort the readings and remove duplicate timestamps
    data = data.dropna(subset=["time"])
    data = data.sort_values("time").drop_duplicates(subset="time")

    # Treat CO₂ readings below 350 ppm as missing
    data.loc[data["co2"] < 350, "co2"] = float("nan")

    # Average the readings into 5-minute intervals
    return (
        data.set_index("time")["co2"]
        .resample("5min")
        .mean()
        .rename("co2")
        .reset_index()
    )


def build_training_table(raw_data):
    """Add the CO₂ reading 30 minutes later as the target."""
    data = resample_5min(raw_data)

    # Move the future CO₂ reading back 6 rows (6 × 5 minutes = 30 minutes)
    data["future_time"] = data["time"].shift(-6)
    data["target"] = data["co2"].shift(-6)

    # Keep only rows where the target is exactly 30 minutes later
    data = data[
        data["future_time"] - data["time"] == pd.Timedelta(minutes=30)
    ]

    # Remove rows without a current CO₂ value or future target
    return (
        data.dropna(subset=["co2", "target"])
        .drop(columns="future_time")
        .reset_index(drop=True)
    )
