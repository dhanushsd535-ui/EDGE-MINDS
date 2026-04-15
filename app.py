from flask import Flask, request, jsonify, send_file
import numpy as np

app = Flask(__name__)

# ===== SIMPLE MODEL LOGIC =====
def predict(data):
    vibration = data[0]
    sound = data[1]

    if vibration == 1 or sound > 550:
        return "Anomaly"
    else:
        return "Normal"


@app.route('/')
def home():
    return send_file("frontend.html")


@app.route('/predict', methods=['POST'])
def predict_api():
    data = request.json

    # ===== VALIDATION (IMPORTANT FIX) =====
    required_fields = ["vibration", "sound", "current", "voltage"]

    for field in required_fields:
        if field not in data or data[field] == "":
            return jsonify({
                "prediction": "⚠️ Please fill all mandatory fields!"
            })

    try:
        values = [
            float(data["vibration"]),
            float(data["sound"]),
            float(data["current"]),
            float(data["voltage"])
        ]
    except:
        return jsonify({
            "prediction": "⚠️ Invalid input!"
        })

    result = predict(values)

    return jsonify({
        "prediction": result
    })


if __name__ == '__main__':
    app.run(debug=True)