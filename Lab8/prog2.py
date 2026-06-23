import cv2
import numpy as np
import matplotlib.pyplot as plt

# ------------------ CONVOLUTION FUNCTION ------------------
def convolution(I, H):
    i_h, i_w = I.shape
    k_h, k_w = H.shape

    H = np.flipud(np.fliplr(H))

    pad_h, pad_w = k_h // 2, k_w // 2
    padded = np.pad(I, ((pad_h, pad_h), (pad_w, pad_w)), mode='constant')

    output = np.zeros((i_h, i_w))

    for i in range(i_h):
        for j in range(i_w):
            region = padded[i:i+k_h, j:j+k_w]
            output[i, j] = np.sum(region * H)

    return output


# ------------------ KERNELS ------------------
def averaging_kernel(size):
    return np.ones((size, size)) / (size * size)

def gaussian_kernel(sigma):
    size = 2 * sigma + 1
    kernel = np.zeros((size, size))
    center = size // 2

    for i in range(size):
        for j in range(size):
            x = i - center
            y = j - center
            kernel[i, j] = np.exp(-(x**2 + y**2) / (2 * sigma**2))

    return kernel / np.sum(kernel)


# ------------------ LOAD IMAGE ------------------
# img = cv2.imread("balloonGrayNoisy.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\balloonGrayNoisy.jpg",0)

# ------------------ APPLY FILTERS ------------------
avg3 = convolution(img, averaging_kernel(3))
avg5 = convolution(img, averaging_kernel(5))
avg7 = convolution(img, averaging_kernel(7))  # 🔥 NEW

g1 = convolution(img, gaussian_kernel(1))
g2 = convolution(img, gaussian_kernel(2))
g3 = convolution(img, gaussian_kernel(3))


# ------------------ DISPLAY ------------------
plt.figure(figsize=(12,8))

titles = [
    "Original",
    "Avg 3x3", "Avg 5x5", "Avg 7x7",
    "Gaussian σ=1", "Gaussian σ=2", "Gaussian σ=3"
]

images = [
    img,
    avg3, avg5, avg7,
    g1, g2, g3
]

for i in range(len(images)):
    plt.subplot(2,4,i+1)
    plt.imshow(np.clip(images[i], 0, 255), cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()