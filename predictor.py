import joblib
import pandas as pd

# Load trained model
model = joblib.load("battery_model.pkl")


def predict_battery_health(data):

    # Features used for prediction
    X = data[[
        "Voltage_measured",
        "Current_measured",
        "Temperature_measured",
        "Current_load",
        "Voltage_load",
        "Time"
    ]]

    # Predict
    prediction = model.predict(X)

    data["Prediction"] = prediction

    healthy = (prediction == "Healthy").sum()
    warning = (prediction == "Warning").sum()
    critical = (prediction == "Critical").sum()

    total = len(prediction)

    if critical > warning:
        status = "Critical"
    elif warning > 0:
        status = "Warning"
    else:
        status = "Healthy"

    return {
        "status": status,
        "healthy": int(healthy),
        "warning": int(warning),
        "critical": int(critical),
        "total": int(total),
        "table": data
    }