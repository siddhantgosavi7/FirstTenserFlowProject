import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load image
from tkinter import Tk, filedialog

# Hide small tkinter window
Tk().withdraw()

# Open file explorer
img_path = filedialog.askopenfilename(
    title="Select Wheat Leaf Image",
    filetypes=[("Image Files", "*.jpg *.png *.jpeg *.jfif")]
)

# Read image
img = cv2.imread(img_path)

# Convert BGR to RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 1. Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Gaussian Blur
blur = cv2.GaussianBlur(img_rgb, (5,5), 0)

# 3. Sharpen Filter
kernel = np.array([
    [0, -1, 0],
    [-1, 5,-1],
    [0, -1, 0]
])

sharpen = cv2.filter2D(img_rgb, -1, kernel)

# 4. CLAHE (Contrast Enhancement)
lab = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2LAB)
l, a, b = cv2.split(lab)

clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8,8)
)

l = clahe.apply(l)

lab = cv2.merge((l, a, b))
clahe_img = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)

# 5. Edge Detection
edges = cv2.Canny(gray, 100, 200)

# Show all images
plt.figure(figsize=(15,10))

plt.subplot(2,3,1)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(blur)
plt.title("Gaussian Blur")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(sharpen)
plt.title("Sharpen Filter")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(clahe_img)
plt.title("CLAHE Enhancement")
plt.axis("off")

plt.subplot(2,3,6)
plt.imshow(edges, cmap="gray")
plt.title("Edge Detection")
plt.axis("off")

plt.tight_layout()
plt.show()