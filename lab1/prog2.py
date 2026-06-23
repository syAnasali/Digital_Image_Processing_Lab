#notes class

#negative transformation S=T(r)=L-1-r --> lighter image appear dark and vice versa.
#--> for rgb image(coloured image) red-> blue, green-> magenta, blue-> yellow.

#for rgb: img=cv2.imread("sample.jpg", cv2 COLOR_BGR2RGB)
#height, width_ = img.shape
#for i in range(0,height-1)
#for j in range (0, width-1)

#pixel=img[i.j]


# 2. Negative Transformation (input images 1,2,3) 
import cv2
import numpy as np
import matplotlib.pyplot as plt

# img=cv2.imread("1.jpg",0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\1.jpg",0)

# Negative Transformation: g(x,y) = 255 - f(x,y)

img_neg = 255 - img                       #  img_neg = cv2.bitwise_not(img) {bitwise_not function bhi use kr skte h isme}
cv2.imshow("original",img)
cv2.imshow("Negative Transformation",img_neg)
cv2.waitKey(0)
cv2.destroyAllWindows()