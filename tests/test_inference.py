
import json
import math
import statistics
import time

import joblib
import pandas as pd


# Load the saved model and the example sensor reading
model = joblib.load("artifacts/model.joblib")

with open("sample.json", "r", encoding="utf-8") as file:
    sample = json.load(file)

# Ask the model to predict using the example CO₂ reading
input_data = pd.DataFrame({"co2": [float(sample["co2"])]})
prediction = model.predict(input_data)[0]

# Check that the prediction is a valid number in a broad ppm range
assert math.isfinite(prediction), "The prediction is not a valid number."
assert 350 <= prediction <= 5000, "The prediction is outside the chosen check range."

print(f"Model loaded and predicted {prediction:.1f} ppm.")


# Check what happens when the CO₂ reading is missing
missing_data = pd.DataFrame({"co2": [float("nan")]})

try:
    model.predict(missing_data)
except ValueError:
    print("Missing CO₂ reading: the model rejected it, as expected.")
else:
    raise AssertionError("The model unexpectedly accepted a missing CO₂ reading.")


# Measure the time for 100 predictions
model.predict(input_data)  # One warm-up prediction
times_ms = []

for _ in range(100):
    start = time.perf_counter()
    model.predict(input_data)
    times_ms.append((time.perf_counter() - start) * 1000)

print(f"Median prediction time: {statistics.median(times_ms):.3f} ms")
print("All checks passed.")
