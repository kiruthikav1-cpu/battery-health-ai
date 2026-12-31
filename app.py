from flask import Flask, render_template, request
import os

from utils.csv_reader import read_csv
from utils.predictor import predict_battery_health

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/upload")
def upload_page():
    return render_template("upload.html")

@app.route("/upload", methods=["POST"])
def upload():

    # Get uploaded file
    file = request.files["battery_file"]

    if file:

        # Save file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Read CSV
        data = read_csv(filepath)

        # Predict battery health
        result = predict_battery_health(data)

        table = result["table"].to_html(
    classes="table table-striped",
    index=False
)

return render_template(
    "dashboard.html",
    table=table,
    result=result
)

    return "No File Uploaded!"


if __name__ == "__main__":
    app.run(debug=True)
@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


@app.route("/report")
def report():
    return render_template("report.html")