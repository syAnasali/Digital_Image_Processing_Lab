import numpy as np
import cv2
import matplotlib.pyplot as plt

# Create blank image
def create_blank(size=128):
    return np.zeros((size, size), dtype=np.float32)

# Image 1: Circle
def create_circle(size=128, radius=30):
    img = create_blank(size)
    center = (size // 2, size // 2)
    cv2.circle(img, center, radius, 1, -1)
    return img

# Image 2: Square
def create_square(size=128, side=40):
    img = create_blank(size)
    start = size // 2 - side // 2
    end = size // 2 + side // 2
    img[start:end, start:end] = 1
    return img

# Image 3: Grid
def create_grid(size=128, step=16, thickness=2):
    img = create_blank(size)
    for i in range(0, size, step):
        img[i:i+thickness, :] = 1
        img[:, i:i+thickness] = 1
    return img

# Gaussian blur
def blur_image(img, ksize=11):
    return cv2.GaussianBlur(img, (ksize, ksize), 0)

# Generate images
img1 = create_circle()
img2 = create_square()
img3 = create_grid()

blur1 = blur_image(img1)
blur2 = blur_image(img2)
blur3 = blur_image(img3)

# Plotting
fig, axes = plt.subplots(3, 3, figsize=(10, 10))

images = [
    (img1, blur1, "1"),
    (img2, blur2, "2"),
    (img3, blur3, "3")
]

for i, (orig, blur, label) in enumerate(images):
    # Original
    axes[i, 0].imshow(orig, cmap='gray', vmin=0, vmax=1)
    axes[i, 0].set_title(f"Image {label} Original")
    axes[i, 0].axis('off')

    # Blurred
    axes[i, 1].imshow(blur, cmap='gray', vmin=0, vmax=1)
    axes[i, 1].set_title(f"Image {label} Blurred")
    axes[i, 1].axis('off')

    # Histogram
    axes[i, 2].hist(blur.ravel(), bins=20, log=True)
    axes[i, 2].set_title(f"Histogram {label}")
    axes[i, 2].set_xlabel("Intensity")
    axes[i, 2].set_ylabel("Frequency")

plt.tight_layout()
plt.show()