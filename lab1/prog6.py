# 2 types 
#     1. without background
#     2. with background 


#6 Intensity-level slicing (input image 15)
# Select appropriate intensity-level range to highlight the bright portion of the image.

import cv2
import numpy as np
import matplotlib.pyplot as plt

# img=cv2.imread("15.png",0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\15.png",0)

row ,col= img.shape

img1 = np.zeros((row,col), dtype=np.uint8)
min_range=10
max_range=60

for i in range(row):
    for j in range(col):
        if img[i][j]>=min_range and img[i][j]<=max_range:
            img1[i][j]=255 #white
        else:
            img1[i][j]=0 #black

cv2.imshow("original",img)
cv2.imshow("Intensity Level Slicing without background",img1)
cv2.waitKey(0)  
cv2.destroyAllWindows()

plt.subplot(2, 2, 3)
plt.title('Histogram of Original Image')
plt.hist(img.ravel(), bins=256, range=[0, 256])
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')
plt.show()