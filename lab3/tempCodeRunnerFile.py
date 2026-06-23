import cv2
import numpy as np

img = cv2.imread('image3.jpg')   # change to image2.jpg if needed
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

rows, cols = gray.shape
output = np.zeros((rows, cols), dtype=np.uint8)

# Apply weighted Mean filter (NEW MATRIX)

for i in range(1, rows-1):
    for j in range(1, cols-1):
        value = (
            gray[i-1, j-1] * 0 + gray[i-1, j] * 1 + gray[i-1, j+1] * 0 +
            gray[i, j-1] * 1   + gray[i, j] * 2   + gray[i, j+1] * 1 +
            gray[i+1, j-1] * 0 + gray[i+1, j] * 1 + gray[i+1, j+1] * 0
        )

        weighted_mean = value / 4
        output[i, j] = int(weighted_mean)

# show images
cv2.imshow("Original Image", gray)
cv2.imshow("Weighted Mean Filter Image", output)
cv2.waitKey(0)
cv2.destroyAllWindows()