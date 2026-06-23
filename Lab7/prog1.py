import cv2
import numpy as np

# Read image (grayscale as required)
# img = cv2.imread("image1.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab7\image1.jpg",0)

h, w = img.shape

# New size
new_w, new_h = 860, 540

# Scaling factors
Sx = new_w / w
Sy = new_h / h

# Output image
resized = np.zeros((new_h, new_w), dtype=np.uint8)

# Nearest Neighbor
for y_new in range(new_h):
    for x_new in range(new_w):

        x_old = int(round(x_new / Sx))
        y_old = int(round(y_new / Sy))

        # Boundary check
        x_old = min(x_old, w - 1)
        y_old = min(y_old, h - 1)

        resized[y_new, x_new] = img[y_old, x_old]

# Show
cv2.imshow("Nearest Neighbor", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()