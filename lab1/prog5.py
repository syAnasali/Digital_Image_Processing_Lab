
#5 5. Exponential Mapping (input images 4,5,6,7,8). Calculate “c” first.

import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image in grayscale
# img = cv2.imread("1.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\4.png",0)

# Check if image is loaded
if img is None:
    print("Error: Image not found")
    exit()

# Normalize the image (0 to 1)
img_norm = img / 255.0

# Scaling factor
c = 1

# Apply Exponential Transformation
exp_img = c * (np.exp(img_norm) - 1)

# Normalize result to 0–255
exp_img = cv2.normalize(exp_img, None, 0, 255, cv2.NORM_MINMAX)

# Convert to uint8
exp_img = exp_img.astype(np.uint8)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Exponential Transformed Image", exp_img)

cv2.waitKey(0)
cv2.destroyAllWindows()