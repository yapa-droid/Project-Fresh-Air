
import argparse
import joblib
import pandas as pd

from utils import resample_5min


# Get the CSV filename from the command
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
args = parser.parse_args()

# Read the new sensor readings from the CSV
raw_data = pd.read_csv(args.input)

# Prepare CO₂ readings the same way as during training
readings = resample_5min(raw_data)

# Find the latest available CO₂ reading
readings = readings.dropna(subset=["co2"])

if readings.empty:
    raise SystemExit("The CSV has no valid CO₂ readings.")

latest = readings.iloc[-1]

# Load the trained model
model = joblib.load("model.joblib")

# Predict CO₂ 30 minutes after the latest reading
input_data = pd.DataFrame({"co2": [latest["co2"]]})
predicted_co2 = model.predict(input_data)[0]
prediction_time = latest["time"] + pd.Timedelta(minutes=30)

print("Prediction time:", prediction_time)
print(f"Predicted CO₂: {predicted_co2:.1f} ppm")
