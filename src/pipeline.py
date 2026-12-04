
import os
import pandas as pd
import joblib

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

from utils import build_training_table


# Read the original sensor data
raw_data = pd.read_csv("HANS.csv")

# Prepare the data and add the CO₂ reading 30 minutes later as the target
data = build_training_table(raw_data)

# Find where the training, validation, and test periods end
train_end = int(len(data) * 0.60)
validation_end = int(len(data) * 0.80)

# Leave a 6-row gap at split boundaries.
# Six rows represent 30 minutes, which prevents target readings crossing splits.
gap = 6

# Divide the data in time order
train = data.iloc[:train_end - gap]
validation = data.iloc[train_end:validation_end - gap]
test = data.iloc[validation_end:]

# Create a model that scales the CO₂ input, then learns a straight-line relationship
model = make_pipeline(
    StandardScaler(),
    LinearRegression()
)

# Teach the model using the training data only
model.fit(train[["co2"]], train["target"])

# Make a folder for the saved model, if it does not already exist
os.makedirs("artifacts", exist_ok=True)

# Save the model where the checklist expects it
joblib.dump(model, "model.joblib")


print("Training rows:", len(train))
print("Validation rows:", len(validation))
print("Test rows:", len(test))
print("Saved model to artifacts/model.joblib")
