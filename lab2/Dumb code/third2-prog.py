import cv2
import numpy as np

img = cv2.imread('image3.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

rows, cols = gray.shape
output = np.zeros((rows, cols), dtype=np.uint8)

# Apply 3x3 Median filter
for i in range(1, rows-1):
    for j in range(1, cols-1):
        window = [
            gray[i-1, j-1], gray[i-1, j], gray[i-1, j+1],
            gray[i, j-1],   gray[i, j],   gray[i, j+1],
            gray[i+1, j-1], gray[i+1, j], gray[i+1, j+1]
        ]
        
        # Sort values
        window.sort()
        
        # Median (middle value of 9 elements)
        median = window[4]
        
        # Assign to output
        output[i, j] = int(median)

# Show images
cv2.imshow("Original Image", gray)
cv2.imshow("3x3 Median Filtered Image", output)
cv2.waitKey(0)
cv2.destroyAllWindows()