"""Flask web app for wheat leaf disease detection."""

from flask import Flask, jsonify, render_template, request

from predict import predict_from_bytes

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024  # 8 MB

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".jfif", ".webp"}


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in {
        ext.lstrip(".") for ext in ALLOWED_EXTENSIONS
    }


@app.route("/")
def index():
    return render_template("index.html")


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
        result = predict_from_bytes(file.read())
        return jsonify(result)
    except Exception as exc:
        return jsonify({"error": f"Prediction failed: {exc}"}), 500


if __name__ == "__main__":
    # Load model once at startup so first request is fast
    from predict import get_classes, get_model

    get_model()
    print("Classes:", get_classes())
    app.run(debug=True, host="127.0.0.1", port=5000)
