import cv2
import numpy as np

# -------- Read Image --------
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab4\image1.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert to int (to avoid overflow)
gray = gray.astype(np.int32)

rows, cols = gray.shape

# Create output image
output = np.zeros((rows, cols), dtype=np.uint8)


# -------- Apply Roberts Cross Operator --------
for i in range(rows - 1):
    for j in range(cols - 1):

        # Gx and Gy (as per lab notes)
        gx = gray[i+1, j+1] - gray[i, j]
        gy = gray[i+1, j]   - gray[i, j+1]

        # Gradient magnitude
        value = abs(gx) + abs(gy)

        # Clip to 0–255
        value = max(0, min(255, value))

        output[i, j] = value


# -------- Show Result --------
cv2.imshow("Original Image", gray.astype(np.uint8))
cv2.imshow("Roberts Edge", output)

cv2.waitKey(0)
cv2.destroyAllWindows()