from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"

model = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = [
    "age",
    "sex",
    "bmi",
    "children",
    "smoker",
    "region",
]

ALLOWED_VALUES = {
    "sex": {"female", "male"},
    "smoker": {"yes", "no"},
    "region": {"northeast", "northwest", "southeast", "southwest"},
}


@app.after_request
def allow_local_frontend(response):
    """Permite usar el formulario desde Flask, Live Server o un archivo local."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


def parse_number(data, field, label, minimum, maximum, integer=False):
    raw_value = data.get(field)

    if raw_value is None or str(raw_value).strip() == "":
        raise ValueError(f"El campo {label} es obligatorio.")

    try:
        value = float(raw_value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"El campo {label} debe ser numérico.") from error

    if integer and not value.is_integer():
        raise ValueError(f"El campo {label} debe ser un número entero.")

    if not minimum <= value <= maximum:
        raise ValueError(
            f"El campo {label} debe estar entre {minimum} y {maximum}."
        )

    return int(value) if integer else value


def parse_category(data, field, label):
    value = str(data.get(field, "")).strip().lower()

    if value not in ALLOWED_VALUES[field]:
        raise ValueError(f"Selecciona un valor válido para {label}.")

    return value


@app.route("/")
def home():
    return render_template("formulario.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok", "model": "insurance"})


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True) or request.form

        insurance_data = {
            "age": parse_number(data, "age", "edad", 18, 64, integer=True),
            "sex": parse_category(data, "sex", "sexo"),
            "bmi": parse_number(data, "bmi", "IMC", 15, 54),
            "children": parse_number(
                data, "children", "dependientes", 0, 5, integer=True
            ),
            "smoker": parse_category(data, "smoker", "hábito de fumar"),
            "region": parse_category(data, "region", "región"),
        }

        input_df = pd.DataFrame([insurance_data], columns=FEATURE_COLUMNS)
        prediction = max(0.0, float(model.predict(input_df)[0]))
        rounded_prediction = round(prediction, 2)

        return jsonify(
            {
                "charges": rounded_prediction,
                "formatted_charges": f"${rounded_prediction:,.2f} USD",
                "mensaje": (
                    "Costo médico estimado: "
                    f"${rounded_prediction:,.2f} USD"
                ),
            }
        )
    except Exception as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
