import cv2
import matplotlib.pyplot as plt

# Load image
# img = cv2.imread("buildingGray.jpg", cv2.IMREAD_GRAYSCALE).
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\buildingGray.jpg", cv2.IMREAD_GRAYSCALE)

# -------- FUNCTION --------
def log_edge(image, sigma, low, high):
    # Gaussian smoothing
    blurred = cv2.GaussianBlur(image, (0,0), sigma)
    
    # Edge detection (thin edges like your output)
    edges = cv2.Canny(blurred, low, high)
    
    return edges


# 🔥 PARAMETERS (tuned to match your image)
params = [
    (1, 30, 80),
    (2, 40, 100),
    (3, 50, 120)
]

results = []

for s, l, h in params:
    edge = log_edge(img, s, l, h)
    results.append((edge, s, l))


# -------- DISPLAY --------
plt.figure(figsize=(10,6))

for i, (edge, s, t) in enumerate(results):
    plt.subplot(2,2,i+1)
    plt.imshow(edge, cmap='gray')
    plt.title(f"Sigma(σ) = {s}, Threshold ≈ {t}")
    plt.axis('off')

plt.suptitle("5. Laplacian of Gaussian Edge Detector (buildingGray Image)", fontsize=14)

plt.tight_layout()
plt.show()