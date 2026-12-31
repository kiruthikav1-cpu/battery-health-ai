import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------
# Dataset Folder
# -----------------------------
DATA_FOLDER = os.path.join("datasets", "data")

print("Loading dataset...")

all_data = []

csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files")

# -----------------------------
# Read all CSV files
# -----------------------------
for file in csv_files:

    path = os.path.join(DATA_FOLDER, file)

    try:
        df = pd.read_csv(path)

        # Keep only required columns
        df = df[
            [
                "Voltage_measured",
                "Current_measured",
                "Temperature_measured",
                "Current_load",
                "Voltage_load",
                "Time",
            ]
        ]

        all_data.append(df)

    except Exception as e:
        print(f"Skipping {file}: {e}")

# -----------------------------
# Merge all files
# -----------------------------
dataset = pd.concat(all_data, ignore_index=True)

print("\nTotal Samples :", len(dataset))

# -----------------------------
# Create Prototype Labels
# -----------------------------
def create_label(row):

    voltage = row["Voltage_measured"]
    temperature = row["Temperature_measured"]

    if voltage >= 4.0 and temperature <= 35:
        return "Healthy"

    elif voltage >= 3.6 and temperature <= 45:
        return "Warning"

    else:
        return "Critical"

dataset["Battery_Health"] = dataset.apply(create_label, axis=1)

print("\nLabel Distribution")
print(dataset["Battery_Health"].value_counts())

# -----------------------------
# Features & Target
# -----------------------------
X = dataset[
    [
        "Voltage_measured",
        "Current_measured",
        "Temperature_measured",
        "Current_load",
        "Voltage_load",
        "Time",
    ]
]

y = dataset["Battery_Health"]

# -----------------------------
# Train/Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -----------------------------
# Train Random Forest
# -----------------------------
print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# Prediction
# -----------------------------
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy :", round(accuracy * 100, 2), "%")

print("\nClassification Report\n")
print(classification_report(y_test, predictions))

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, "battery_model.pkl")

print("\nModel saved successfully!")
print("File: battery_model.pkl")