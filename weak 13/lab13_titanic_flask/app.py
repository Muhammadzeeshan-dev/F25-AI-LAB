import joblib
import pandas as pd
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
pipeline = joblib.load("best_titanic_pipeline.joblib")

REQUIRED_FIELDS = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]

HTML_PAGE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Titanic Survival Predictor</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 560px; margin: 40px auto; background: #0b132b; color: #e2e8f0; }
    label { display: block; margin-top: 10px; font-size: 14px; }
    input, select { width: 100%; padding: 8px; margin-top: 4px; border-radius: 4px; border: 1px solid #334155; background: #1c2541; color: #f8fafc; }
    button { margin-top: 16px; padding: 10px 16px; background: #0f766e; color: #fff; border: 0; border-radius: 4px; cursor: pointer; font-weight: bold; }
    #out { margin-top: 16px; padding: 12px; background: #1c2541; border-left: 4px solid #d4af37; border-radius: 4px; font-size: 15px; }
  </style>
</head>
<body>
  <h2>Titanic Survival Predictor</h2>
  <form id="predForm">
    <label>Pclass (1, 2, 3) <input name="Pclass" type="number" min="1" max="3" value="1" required></label>
    <label>Sex <select name="Sex"><option value="female">female</option><option value="male">male</option></select></label>
    <label>Age <input name="Age" type="number" step="0.1" value="29" required></label>
    <label>SibSp <input name="SibSp" type="number" value="0" required></label>
    <label>Parch <input name="Parch" type="number" value="0" required></label>
    <label>Fare <input name="Fare" type="number" step="0.01" value="80.0" required></label>
    <label>Embarked <select name="Embarked"><option value="S">S</option><option value="C">C</option><option value="Q">Q</option></select></label>
    <button type="submit">Predict</button>
  </form>
  <div id="out">Output will appear here.</div>
  <script>
    document.getElementById("predForm").addEventListener("submit", async (e) => {
      e.preventDefault();
      const fd = new FormData(e.target);
      const payload = Object.fromEntries(fd.entries());
      const res = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      const out = document.getElementById("out");
      if (!res.ok || data.error) {
        out.textContent = "Error: " + (data.error || "Invalid input");
        return;
      }
      const status = data.Survived === 1 ? "Survived" : "Did not survive";
      const pct = data.survival_probability !== null ? ` (${(data.survival_probability * 100).toFixed(2)}%)` : "";
      out.textContent = `Prediction: ${status}${pct}`;
    });
  </script>
</body>
</html>
"""

def validate_payload(data):
    if not isinstance(data, dict):
        return None, "Request body must be a JSON object."
    missing = [f for f in REQUIRED_FIELDS if f not in data or data[f] in (None, "")]
    if missing:
        return None, f"Missing required fields: {', '.join(missing)}"
    try:
        row = {
            "Pclass": int(data["Pclass"]),
            "Sex": str(data["Sex"]).strip().lower(),
            "Age": float(data["Age"]),
            "SibSp": int(data["SibSp"]),
            "Parch": int(data["Parch"]),
            "Fare": float(data["Fare"]),
            "Embarked": str(data["Embarked"]).strip().upper(),
        }
    except (ValueError, TypeError):
        return None, "Invalid numeric value in input fields."
    if row["Pclass"] not in (1, 2, 3):
        return None, "Pclass must be 1, 2, or 3."
    if row["Sex"] not in ("male", "female"):
        return None, "Sex must be male or female."
    if row["Embarked"] not in ("C", "Q", "S"):
        return None, "Embarked must be C, Q, or S."
    if row["Age"] < 0 or row["Fare"] < 0 or row["SibSp"] < 0 or row["Parch"] < 0:
        return None, "Numeric fields cannot be negative."
    return row, None

@app.get("/")
def index():
    return render_template_string(HTML_PAGE)

@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    row, err = validate_payload(data)
    if err:
        return jsonify({"error": err}), 400
    df_row = pd.DataFrame([row])
    pred = int(pipeline.predict(df_row)[0])
    proba = None
    if hasattr(pipeline, "predict_proba"):
        proba = round(float(pipeline.predict_proba(df_row)[0][1]), 4)
    return jsonify({"Survived": pred, "survival_probability": proba})

if __name__ == "__main__":
    app.run(debug=True, port=5000)