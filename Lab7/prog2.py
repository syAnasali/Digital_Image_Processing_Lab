import cv2
import numpy as np

# img = cv2.imread("image1.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab7\image1.jpg",0)

h, w = img.shape
new_w, new_h = 860, 540

Sx = new_w / w
Sy = new_h / h

resized = np.zeros((new_h, new_w), dtype=np.uint8)

for y_new in range(new_h):
    for x_new in range(new_w):

        # Map to original
        x = x_new / Sx
        y = y_new / Sy

        x1 = int(np.floor(x))
        y1 = int(np.floor(y))

        x2 = min(x1 + 1, w - 1)
        y2 = min(y1 + 1, h - 1)

        a = x - x1
        b = y - y1

        # Bilinear formula
        value = (1 - a) * (1 - b) * img[y1, x1] + \
                a * (1 - b) * img[y1, x2] + \
                (1 - a) * b * img[y2, x1] + \
                a * b * img[y2, x2]

        resized[y_new, x_new] = int(value)

cv2.imshow("Bilinear", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()