# Gamma Transformation #27/01/2026
# effect of gamma = 1.  gamma<1 --> expands dark regions(img become brighter) 
#                   2.  gamma>1 --> compresses dark regions(img become darker)
#                   3.  gamma = 1 --> no change


# 3. Gamma Transformation (input image 11)
# Take the following values of 𝛾 : 0.50, 0.10, 2.0, 4.0

import cv2
import numpy as np
import matplotlib.pyplot as plt


# img=cv2.imread("1.jpg",0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\11.png",0)

# Gamma Transformation: g(x,y) = c * [f(x,y)]^γ

for gamma in [0.5, 0.1, 2.0, 4.0]:

    gamma_corrected = np.array(255*(img /255) ** gamma, dtype = 'uint8')
    cv2.imshow("Gamma value: "+str(gamma), gamma_corrected)
cv2.imshow("original",img)
cv2.waitKey(0)
cv2.destroyAllWindows()