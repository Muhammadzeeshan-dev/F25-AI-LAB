from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Trained model load karein
model = joblib.load("titanic_model.joblib")

FEATURE_NAMES = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]


@app.route("/", methods=["GET", "POST"])
def index():
    prediction_text = None
    error_text = None

    if request.method == "POST":
        try:
            pclass = int(request.form.get("Pclass", ""))
            sex = int(request.form.get("Sex", ""))
            age = float(request.form.get("Age", ""))
            sibsp = int(request.form.get("SibSp", ""))
            parch = int(request.form.get("Parch", ""))
            fare = float(request.form.get("Fare", ""))
            embarked = int(request.form.get("Embarked", ""))

            # Input validation
            if pclass not in [1, 2, 3]:
                raise ValueError("Pclass must be 1, 2, or 3.")
            if sex not in [0, 1]:
                raise ValueError("Invalid value for Sex.")
            if age < 0 or age > 120:
                raise ValueError("Age must be between 0 and 120.")
            if sibsp < 0 or sibsp > 20:
                raise ValueError("SibSp must be between 0 and 20.")
            if parch < 0 or parch > 20:
                raise ValueError("Parch must be between 0 and 20.")
            if fare < 0:
                raise ValueError("Fare cannot be negative.")
            if embarked not in [0, 1, 2]:
                raise ValueError("Invalid value for Embarked.")

            input_df = pd.DataFrame(
                [[pclass, sex, age, sibsp, parch, fare, embarked]],
                columns=FEATURE_NAMES,
            )

            pred = int(model.predict(input_df)[0])
            proba = model.predict_proba(input_df)[0][pred] * 100

            if pred == 1:
                prediction_text = f"Survived (Yes) — Confidence: {proba:.1f}%"
            else:
                prediction_text = f"Did Not Survive (No) — Confidence: {proba:.1f}%"

        except ValueError as ve:
            error_text = f"Input Error: {ve}"
        except Exception:
            error_text = "Please enter valid numeric values in all fields."

    return render_template(
        "index.html",
        prediction_text=prediction_text,
        error_text=error_text,
    )


if __name__ == "__main__":
    app.run(debug=True)