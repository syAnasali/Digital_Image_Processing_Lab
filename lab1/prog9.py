#Formula-> S=r-rmin/rmax-rmin * 255

#9 Contrast/Histogram Stretching (input image 20)

import cv2
import numpy as np
import matplotlib.pyplot as plt

# img = cv2.imread("Input Images/20.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\20.jpg",0)

#Min & Max intensity values

r_min = np.min(img)
r_max= np.max(img)

#Stretching
Stretched = ((img-r_min)/(r_max-r_min) * 255)
Stretched = Stretched.astype(np.uint8)
plt.figure(figsize=(10,4)) 
plt.subplot(1,2,1)
plt.title('Original Image')
plt.imshow(img, cmap='gray')
plt.axis('off')
plt.title('Histogram Stretched Image')
plt.imshow(Stretched, cmap='gray')
plt.axis('off')
plt.show()

#Histogram Plot (Before & After)

# plt.figure(figsize=(10,4))
# plt.subplot(1,2,1)
# plt.title('Original Histogram')
# plt.hist(img.ravel(), 256, [0,256])
# plt.subplot(1,2,2)
# plt.title('Stretched Histogram')
# plt.hist(Stretched.ravel(), 256, [0,256])
# plt.show()