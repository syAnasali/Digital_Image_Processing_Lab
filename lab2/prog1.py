import cv2
import numpy as np

# Step 1: Read image in grayscale
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image1.jpg", 0)

# Step 2: Create empty output image
rows, cols = img.shape
output = np.zeros((rows, cols), dtype=np.uint8)

# Step 3: Calculate histogram
hist = np.zeros(256)

for i in range(rows):
    for j in range(cols):
        intensity = img[i, j]
        hist[intensity] += 1

# Step 4: Calculate CDF (cumulative sum)
cdf = np.zeros(256)
cdf[0] = hist[0]

for i in range(1, 256):
    cdf[i] = cdf[i-1] + hist[i]

# Step 5: Normalize CDF
cdf = cdf / (rows * cols)

# Step 6: Apply formula
for i in range(rows):
    for j in range(cols):
        output[i, j] = int(cdf[img[i, j]] * 255)

# Step 7: Show result
cv2.imshow("Original Image", img)
cv2.imshow("Equalized Image", output)
cv2.waitKey(0)
cv2.destroyAllWindows()