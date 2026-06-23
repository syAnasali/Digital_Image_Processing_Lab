import cv2
import numpy as np

# Read image
# img = cv2.imread("image2.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab6\image2.jpg",0)
rows, cols = img.shape

# Output image (float because values go up to 6561)
output = np.zeros((rows, cols), dtype=np.float32)

# 8-neighbours (clockwise from top-left)
neighbors = [(-1, -1), (-1, 0), (-1, 1),
             (0, 1), (1, 1), (1, 0),
             (1, -1), (0, -1)]

# Tolerance (important parameter)
t = 0.1

# Process each pixel (ignore border)
for i in range(1, rows - 1):
    for j in range(1, cols - 1):

        Ic = img[i, j]
        ternary_pattern = []

        for dx, dy in neighbors:
            In = img[i + dx, j + dy]

            if In >= (1 + t) * Ic:
                ternary_pattern.append(2)
            elif In <= (1 - t) * Ic:
                ternary_pattern.append(0)
            else:
                ternary_pattern.append(1)

        # Convert ternary to decimal (base-3)
        decimal_value = 0
        for k in range(8):
            decimal_value += ternary_pattern[k] * (3 ** (7 - k))

        output[i, j] = decimal_value

# Normalize (0–6561 → 0–255)
output_norm = (output / 6561) * 255
output_norm = output_norm.astype(np.uint8)

# Display
cv2.imshow("Original", img)
cv2.imshow("SILTP Output", output_norm)
cv2.waitKey(0)
cv2.destroyAllWindows()