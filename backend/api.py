from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import os
from utils import predict_crop, recommend_crop

print("🚀 Starting Smart Agriculture API...")

app = Flask(__name__)
CORS(app)

# ------------------ LOAD MODEL SAFELY ------------------ #

try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_PATH = os.path.join(BASE_DIR, "../model/crop_model.pkl")

    print("📁 Loading model from:", MODEL_PATH)

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    print("✅ Model loaded successfully!")

except Exception as e:
    print("❌ Error loading model:", str(e))
    model = None


# ------------------ ROUTES ------------------ #

@app.route("/")
def home():
    return jsonify({"message": "Smart Agriculture AI API is running"})


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    try:
        data = request.get_json()

        # Validate input
        required_fields = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400

        # Extract values
        input_data = [
            float(data["N"]),
            float(data["P"]),
            float(data["K"]),
            float(data["temperature"]),
            float(data["humidity"]),
            float(data["ph"]),
            float(data["rainfall"])
        ]

        input_array = np.array(input_data).reshape(1, -1)

        # Predictions
        best_crop = predict_crop(model, input_array)
        top_crops = recommend_crop(model, input_array)

        return jsonify({
            "best_crop": best_crop,
            "top_crops": top_crops
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ------------------ RUN SERVER ------------------ #

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)