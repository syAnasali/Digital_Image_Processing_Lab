# Convert the image 3 from rgb model to hsv model


import cv2
import numpy as np
# img= cv2.imread('image3.jpg')
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab3\image3.jpg")
img=img.astype('float32') / 255.0
rows, cols, channels = img.shape
hsv= np.zeros_like(img)
for i in range(rows):
    for j in range (cols):
        b, g, r = img[i, j]
        Cmax=max(r,g,b)
        Cmin=min(r,g,b)

        delta=Cmax-Cmin

        #Hue
        if delta==0:
            h=0
        elif Cmax==r:
            h=(60*(g-b)/delta)%360
        elif Cmax==g:
            h=60*((b-r)/delta+2)
        else:
            h=60*((r-g)/delta+4)

        #saturation
        if Cmax==0:
            S=0
        else:
            S=delta/Cmax

        #value
        V=Cmax

        #assign to hsv
        hsv[i, j] = [h, S, V]

#Display
cv2.imshow("HSV", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()
