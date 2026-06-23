import cv2
import numpy as np
import matplotlib.pyplot as plt


def convolution(I, H):
    i_h, i_w = I.shape
    k_h, k_w = H.shape

    H = np.flipud(np.fliplr(H))  # Flip kernel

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


# Edge kernels
sobel_x = np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
sobel_y = np.array([[-1,0,1],[-2,0,2],[-1,0,1]])

prewitt_x = np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
prewitt_y = np.array([[-1,-1,-1],[0,0,0],[1,1,1]])


# ------------------ LOAD IMAGE ------------------
# img = cv2.imread("balloonGrayNoisy.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\balloonGrayNoisy.jpg",0)


# ------------------ APPLY FILTERS ------------------
avg3 = convolution(img, averaging_kernel(3))
avg5 = convolution(img, averaging_kernel(5))

g1 = convolution(img, gaussian_kernel(1))
g2 = convolution(img, gaussian_kernel(2))
g3 = convolution(img, gaussian_kernel(3))

sobel_x_img = convolution(img, sobel_x)
sobel_y_img = convolution(img, sobel_y)

prewitt_x_img = convolution(img, prewitt_x)
prewitt_y_img = convolution(img, prewitt_y)


# ------------------ DISPLAY ------------------
plt.figure(figsize=(12,10))

titles = [
    "Original",
    "Avg 3x3", "Avg 5x5",
    "Gaussian σ=1", "Gaussian σ=2", "Gaussian σ=3",
    "Sobel X", "Sobel Y",
    "Prewitt X", "Prewitt Y"
]

images = [
    img,
    avg3, avg5,
    g1, g2, g3,
    sobel_x_img, sobel_y_img,
    prewitt_x_img, prewitt_y_img
]

for i in range(len(images)):
    plt.subplot(4,3,i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()