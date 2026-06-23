import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load images
# img1 = cv2.imread("walk_1.jpg", 0)
# img2 = cv2.imread("walk_2.jpg", 0)
img1 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\walk_1.jpg",0)
img2 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab8\walk_2.jpg",0)

# Convert to float (like MATLAB double)
g1 = img1.astype(np.float32)
g2 = img2.astype(np.float32)

# Subtract
result = g1 - g2

# Take absolute (important as per PDF)
result_abs = np.abs(result)

# Convert back to display
result_abs = result_abs.astype(np.uint8)

# Show ONLY result
plt.imshow(result_abs, cmap='gray')
plt.title("Absolute Difference Image")
plt.axis('off')
plt.show()