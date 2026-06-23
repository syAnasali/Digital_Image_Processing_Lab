import cv2
import matplotlib.pyplot as plt

# Load image
# img = cv2.imread("tire.tif", cv2.IMREAD_GRAYSCALE)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\tire.tif", cv2.IMREAD_GRAYSCALE)


# Histogram Equalization
img_eq = cv2.equalizeHist(img)

# ------------------ DISPLAY (MATCH YOUR FORMAT) ------------------
plt.figure(figsize=(10,8))

# Original Image
plt.subplot(2,2,1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis('off')

# Equalized Image
plt.subplot(2,2,2)
plt.imshow(img_eq, cmap='gray')
plt.title("Tire Equalized Image")
plt.axis('off')

# Original Histogram
plt.subplot(2,2,3)
plt.hist(img.ravel(), bins=256, range=[0,256])
plt.title("Original Histogram")

# Equalized Histogram
plt.subplot(2,2,4)
plt.hist(img_eq.ravel(), bins=256, range=[0,256])
plt.title("Equalized Histogram")

plt.suptitle("4. Tire Equalized Image and Histogram", fontsize=14)

plt.tight_layout()
plt.show()