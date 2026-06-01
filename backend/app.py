"""REST API for Render — wheat leaf disease detection."""

import os

from flask import Flask, jsonify, request
from flask_cors import CORS

from predict import get_classes, get_model, predict_from_bytes

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

_default_origins = (
    "https://siddhantgosavi7.github.io,"
    "http://127.0.0.1:5500,"
    "http://localhost:5500"
)
_cors_origins = [
    o.strip()
    for o in os.environ.get("ALLOWED_ORIGINS", _default_origins).split(",")
    if o.strip()
]
CORS(app, origins=_cors_origins, supports_credentials=False)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "jfif", "webp"}


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# Load model when the worker starts (important for gunicorn on Render)
get_model()
print("Model loaded. Classes:", get_classes())


@app.route("/")
def health():
    return jsonify({"status": "ok", "service": "wheat-disease-api"})


@app.route("/health")
def health_check():
    return jsonify({"status": "ok"})


@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    if not file or not file.filename:
        return jsonify({"error": "No image selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type. Use JPG, PNG, or JFIF."}), 400

    try:
        return jsonify(predict_from_bytes(file.read()))
    except Exception as exc:
        return jsonify({"error": f"Prediction failed: {exc}"}), 500
