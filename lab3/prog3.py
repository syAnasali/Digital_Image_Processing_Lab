#Apply laplacian (second derivative) for sharpening of image 2 laplacian edges is a second order derivate used to highlight edges and fine details which makes it useful for image sharpening.

# common laplacian masks:

# 1. Neighbour laplacian : [0 -1 0 ]  [-1 4 -1]  [0 -1 0 ]

# 2.* neighbour laplacian  [-1 -1 -1 ]  [-1 8 -1 ]   [-1 -1 -1 ]  


#apply laplacian (sd) for sharpening of image 2

import cv2
import numpy as np
# img=cv2.imread('image2.jpg')
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab3\image2.jpg")
gray= cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
rows, cols= gray.shape
output=np.zeros((rows, cols), dtype=np.uint8)

#apply laplacian sharpening
for i in range(1, rows-1):
    for j in range(1, cols-1):
        laplacian=(4*gray[i,j]-gray[i-1,j]-gray[i+1,j]-gray[i,j-1]-gray[i,j+1])
        value=gray[i,j] + laplacian

        #clip values 0-255
        value = max(0 , min(255, value))
        output[i , j] = value

cv2.imshow("Original", gray)
cv2.imshow("Sharpened", output)
cv2.waitKey(0)
cv2.destroyAllWindows()