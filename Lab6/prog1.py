import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image
# img = cv2.imread("in000081.jpg", 0)  # grayscale
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab6\in000081.jpg",0)

# Convert to binary (if not already)
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# Structuring element (3x3 kernel)
kernel = np.ones((3, 3), dtype=np.uint8)

# -------- EROSION --------
def erosion(image, kernel):
    k_h, k_w = kernel.shape
    pad_h, pad_w = k_h // 2, k_w // 2

    padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode='constant')
    output = np.zeros_like(image)

    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            region = padded[i:i+k_h, j:j+k_w]
            if np.all(region[kernel == 1] == 255):
                output[i, j] = 255
            else:
                output[i, j] = 0
    return output

# -------- DILATION --------
def dilation(image, kernel):
    k_h, k_w = kernel.shape
    pad_h, pad_w = k_h // 2, k_w // 2

    padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode='constant')
    output = np.zeros_like(image)

    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            region = padded[i:i+k_h, j:j+k_w]
            if np.any(region[kernel == 1] == 255):
                output[i, j] = 255
            else:
                output[i, j] = 0
    return output

# -------- OPENING (Best for noise removal) --------
eroded = erosion(binary, kernel)
opened = dilation(eroded, kernel)

# -------- DISPLAY --------
plt.figure(figsize=(10, 6))

plt.subplot(1, 3, 1)
plt.title("Binary")
plt.imshow(binary, cmap='gray')

plt.subplot(1, 3, 2)
plt.title("Erosion")
plt.imshow(eroded, cmap='gray')

plt.subplot(1, 3, 3)
plt.title("Opening (Noise Removed)")
plt.imshow(opened, cmap='gray')

plt.tight_layout()
plt.show()