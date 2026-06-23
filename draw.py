import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('Blank', blank)

# point the image a certain color

blank[200:300, 400:600] = 0, 0, 255
cv.imshow('Green', blank)

# draw a rectangle
cv.rectangle(blank, (100,100), (blank.shape[1]//2, blank.shape[0]//2), (0,250,0), thickness=-1)
cv.imshow('reactangle', blank)

#draw a circle
cv.circle(blank, (255,255), 40, (255,0,0), thickness=3)
cv.imshow('circle', blank)

#draw a line
cv.line(blank, (100,100), (blank.shape[1]//2, blank.shape[0]//2), (0,250,0), thickness=3)
cv.imshow('line', blank)

# write text on image
cv.putText(blank, 'HELLO', (255,255), cv.FONT_HERSHEY_COMPLEX, 1.0, (0,255,0), thickness=2)
cv.imshow('text',blank)
cv.waitKey(0)