# Apply 3x3 Sobel operator on Image 2

import cv2
import numpy as np
# img= cv2.imread('image2.jpg')
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab3\image3.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
rows, cols = gray.shape
output=np.zeros((rows, cols), dtype=np.uint8)

gx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.int32)
gy = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.int32)

for i in range(1, rows - 1):
	for j in range(1, cols - 1):
		sx = 0
		sy = 0

		for m in range(-1, 2):
			for n in range(-1, 2):
				pixel = int(gray[i + m, j + n])
				sx += pixel * gx[m + 1, n + 1]
				sy += pixel * gy[m + 1, n + 1]

		value = abs(sx) + abs(sy)
		output[i, j] = np.uint8(np.clip(value, 0, 255))

cv2.imshow("Original", gray)
cv2.imshow("Sobel Edge", output)
cv2.waitKey(0)
cv2.destroyAllWindows()