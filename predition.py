import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import json
import matplotlib.pyplot as plt

# =========================
# Load Model
# =========================
model = tf.keras.models.load_model("wheat_model.h5")

# =========================
# Load Class Names
# =========================
with open("classes.json", "r") as f:
    class_indices = json.load(f)

classes = list(class_indices.keys())

# =========================
# Image Path
# =========================
img_path = "rust.jpg"

# =========================
# Load and preprocess image
# =========================
img = image.load_img(img_path, target_size=(224,224))

plt.imshow(img)
plt.title("Input Image")
plt.axis("off")
plt.show()

img_array = image.img_to_array(img)
img_array = img_array / 255.0
img_array = np.expand_dims(img_array, axis=0)

# =========================
# Prediction
# =========================
prediction = model.predict(img_array)

print("\nPrediction Scores:")

for i, disease in enumerate(classes):
    print(f"{disease}: {prediction[0][i]*100:.2f}%")

predicted_index = np.argmax(prediction)
confidence = np.max(prediction)

print("Raw Prediction:", prediction)

# Confidence Threshold
if confidence < 0.40:
    print("Prediction uncertain. Use a clearer image.")
else:
    predicted_class = classes[predicted_index]

    print("\nPrediction:", predicted_class)
    print("Confidence:", round(confidence * 100, 2), "%")