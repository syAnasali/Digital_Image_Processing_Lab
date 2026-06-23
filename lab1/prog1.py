#Gray-level Mapping (input images) #21/01/2026
#Mapping functions:
#i. g(𝑥,𝑦) = 𝑓(𝑥,𝑦)+10
#ii.g(𝑥,𝑦) = 0.5*𝑓(𝑥,𝑦)+20

import cv2
import numpy as np
import matplotlib.pyplot as plt

# img=cv2.imread("1.jpg",0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\1.jpg")

# Transformation1: f(x,y)+10
g1=cv2.add(img,10)
g1=np.clip(g1,0,255)
g1=g1.astype(np.uint8)

# Transformation 2: 0.5*f(x,y)+20
g2=0.5*cv2.add(img, 20)
g2=np.clip(g2,0,255)
g2=g2.astype(np.uint8)

cv2.imshow("original",img)
cv2.imshow("f(x,y)+10",g1)
cv2.imshow("0.5f(x,y)+20",g2)
cv2.waitKey(0)
cv2.destroyAllWindows()