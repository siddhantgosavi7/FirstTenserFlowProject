import tkinter as tk
from tkinter import filedialog, messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from PIL import Image, ImageTk
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import json

# ==========================
# Load Model
# ==========================
model = tf.keras.models.load_model("wheat_model.h5")

# Load Classes
# ==========================
# Load Classes
# ==========================
with open("classes.json", "r") as f:
    class_indices = json.load(f)

# Correct class order
classes = list(class_indices.keys())

# Clean names for display
classes = [
    cls.replace("_train", "")
    for cls in classes
]

print("Classes:", classes)

# Global variable
img_path = None

# ==========================
# Upload Image Function
# ==========================
def upload_image():
    global img_path

    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.jfif")]
    )

    if file_path:
        img_path = file_path

        img = Image.open(file_path)
        img = img.resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)

        image_label.config(image=img_tk)
        image_label.image = img_tk

        result_label.config(text="Image Loaded Successfully", foreground="blue")
        confidence_label.config(text="")

# ==========================
# Predict Function
# ==========================
def predict_disease():
    global img_path

    if img_path is None:
        messagebox.showwarning("Warning", "Please upload an image first!")
        return

    # Load image
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    prediction = model.predict(img_array)
    print("\nPrediction Scores:")

    for i, disease in enumerate(classes):
      print(f"{disease}: {prediction[0][i]*100:.2f}%")

    predicted_index = np.argmax(prediction)
    confidence = np.max(prediction)

    # Confidence threshold
    if confidence < 0.70:
        result_label.config(
            text="Prediction Uncertain\nUse Clear Image",
            foreground="orange"
        )
        confidence_label.config(
            text=f"Confidence: {confidence*100:.2f}%"
        )
        return

    if confidence < 0.55:
        predicted_class = "healthy"
    else:
        predicted_class = classes[predicted_index]
    # Healthy / Diseased status
    if predicted_class.lower() == "healthy":
        status = "Healthy Leaf"
        color = "green"
    else:
        status = "Diseased Leaf"
        color = "red"

    result_label.config(
        text=f"Disease: {predicted_class}",
        foreground=color
    )

    confidence_label.config(
        text=f"Confidence: {confidence*100:.2f}%\nStatus: {status}"
    )

# ==========================
# GUI Window
# ==========================
app = tb.Window(themename="flatly")
app.title("Wheat Leaf Disease Detection")
app.geometry("700x750")
app.resizable(False, False)

# Title
title_label = tb.Label(
    app,
    text="WHEAT LEAF DISEASE DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bootstyle="success"
)
title_label.pack(pady=20)

# Image Display
image_label = tk.Label(app, bg="lightgray", width=40, height=18)
image_label.pack(pady=15)

# Buttons Frame
button_frame = tb.Frame(app)
button_frame.pack(pady=10)

upload_btn = tb.Button(
    button_frame,
    text="Upload Image",
    bootstyle="primary",
    command=upload_image,
    width=20
)
upload_btn.grid(row=0, column=0, padx=10)

predict_btn = tb.Button(
    button_frame,
    text="Predict Disease",
    bootstyle="success",
    command=predict_disease,
    width=20
)
predict_btn.grid(row=0, column=1, padx=10)

# Result Labels
result_label = tb.Label(
    app,
    text="Upload Wheat Leaf Image",
    font=("Arial", 18, "bold")
)
result_label.pack(pady=20)

confidence_label = tb.Label(
    app,
    text="",
    font=("Arial", 15)
)
confidence_label.pack()

# Footer
footer = tb.Label(
    app,
    text="AI Based Wheat Disease Detection",
    font=("Arial", 10)
)
footer.pack(side="bottom", pady=10)

# Run App
app.mainloop()