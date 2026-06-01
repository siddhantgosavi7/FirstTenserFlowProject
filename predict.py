"""Shared prediction logic for desktop GUI and web app."""

import json
from io import BytesIO
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image
from tensorflow.keras.preprocessing import image as keras_image

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "wheat_model.h5"
CLASSES_PATH = BASE_DIR / "classes.json"

_model = None
_classes = None


def get_model():
    global _model
    if _model is None:
        _model = tf.keras.models.load_model(MODEL_PATH)
    return _model


def get_classes():
    global _classes
    if _classes is None:
        with open(CLASSES_PATH, encoding="utf-8") as f:
            class_indices = json.load(f)
        _classes = [name.replace("_train", "") for name in class_indices.keys()]
    return _classes


def _run_model(img_array: np.ndarray) -> dict:
    model = get_model()
    classes = get_classes()

    prediction = model.predict(img_array, verbose=0)
    scores = [
        {"class": disease, "percent": round(float(prediction[0][i] * 100), 2)}
        for i, disease in enumerate(classes)
    ]

    predicted_index = int(np.argmax(prediction))
    confidence = float(np.max(prediction))

    if confidence < 0.70:
        return {
            "uncertain": True,
            "message": "Prediction uncertain — use a clearer image",
            "confidence": confidence,
            "confidence_percent": round(confidence * 100, 2),
            "scores": scores,
        }

    if confidence < 0.55:
        predicted_class = "healthy"
    else:
        predicted_class = classes[predicted_index]

    is_healthy = predicted_class.lower() == "healthy"
    return {
        "uncertain": False,
        "disease": predicted_class,
        "confidence": confidence,
        "confidence_percent": round(confidence * 100, 2),
        "status": "Healthy Leaf" if is_healthy else "Diseased Leaf",
        "is_healthy": is_healthy,
        "scores": scores,
    }


def _preprocess(pil_image: Image.Image) -> np.ndarray:
    img = pil_image.convert("RGB").resize((224, 224))
    arr = keras_image.img_to_array(img) / 255.0
    return np.expand_dims(arr, axis=0)


def predict_from_path(img_path: str | Path) -> dict:
    pil_image = Image.open(img_path)
    return _run_model(_preprocess(pil_image))


def predict_from_bytes(data: bytes) -> dict:
    pil_image = Image.open(BytesIO(data))
    return _run_model(_preprocess(pil_image))
