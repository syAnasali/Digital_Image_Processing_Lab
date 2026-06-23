#4 Logarithmic Mapping (input images 9,10). Calculate “c” first. 

import cv2 
import numpy as np
import matplotlib.pyplot as plt

# img= cv2.imread('sample.jpg')
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\10.png",0)
#log transform

c= 255 * (np.log(1 + np.max(img)))

log_transformed = c * np.log ( 1 + img )  
log_transformed = np.array (log_transformed, np.uint8)

cv2.imshow('log_transformed' , log_transformed)

cv2.waitKey(0)
cv2.destroyAllWindows()
