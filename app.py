
from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np
import os

app = Flask(__name__)

# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load trained model
model_path = os.path.join(BASE_DIR, "Wine_Quality.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)


# 11 Features in the correct model order
columns = [
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol"
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        prediction=None,
        error=None
    )


@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get 11 input values
        values = [
            float(request.form["fixed_acidity"]),
            float(request.form["volatile_acidity"]),
            float(request.form["citric_acid"]),
            float(request.form["residual_sugar"]),
            float(request.form["chlorides"]),
            float(request.form["free_sulfur_dioxide"]),
            float(request.form["total_sulfur_dioxide"]),
            float(request.form["density"]),
            float(request.form["ph"]),
            float(request.form["sulphates"]),
            float(request.form["alcohol"])
        ]

        # Convert input into DataFrame
        input_data = pd.DataFrame(
            [values],
            columns=columns
        )

        # Predict
        result = model.predict(input_data)

        # Convert NumPy result to Python value
        prediction = result[0]

        if isinstance(prediction, np.generic):
            prediction = prediction.item()

        # Display prediction
        return render_template(
            "index.html",
            prediction=prediction,
            error=None
        )

    except ValueError:
        return render_template(
            "index.html",
            prediction=None,
            error="Please enter valid numeric values in all 11 fields."
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction=None,
            error="Prediction Error: " + str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)
