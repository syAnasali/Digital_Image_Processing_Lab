import cv2
import numpy as np

# Step 1: Read both images in grayscale
# img1 = cv2.imread('image2.jpg', 0)   # input image
img1 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image1.jpg", 0)
# img2 = cv2.imread('image2.jpg', 0)   # reference image
img2 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image2.jpg", 0)

# Step 2: Calculate histogram
hist1 = np.zeros(256)
hist2 = np.zeros(256)

rows1, cols1 = img1.shape
rows2, cols2 = img2.shape

# Histogram for image2
for i in range(rows1):
    for j in range(cols1):
        hist1[img1[i, j]] += 1

# Histogram for imagex
for i in range(rows2):
    for j in range(cols2):
        hist2[img2[i, j]] += 1

# Step 3: Compute CDF
cdf1 = np.zeros(256)
cdf2 = np.zeros(256)

cdf1[0] = hist1[0]
cdf2[0] = hist2[0]

for i in range(1, 256):
    cdf1[i] = cdf1[i-1] + hist1[i]
    cdf2[i] = cdf2[i-1] + hist2[i]

# Normalize CDF
cdf1 = cdf1 / (rows1 * cols1)
cdf2 = cdf2 / (rows2 * cols2)

# Step 4: Create mapping
mapping = np.zeros(256, dtype=np.uint8)

for i in range(256):
    diff = abs(cdf1[i] - cdf2)
    mapping[i] = np.argmin(diff)

# Step 5: Apply mapping
output = np.zeros_like(img1)

for i in range(rows1):
    for j in range(cols1):
        output[i, j] = mapping[img1[i, j]]

# Step 6: Show result
cv2.imshow("Input Image (image2)", img1)
cv2.imshow("Reference Image (imagex)", img2)
cv2.imshow("Matched Image", output)

cv2.waitKey(0)
cv2.destroyAllWindows()