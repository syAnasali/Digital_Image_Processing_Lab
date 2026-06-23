import cv2 as cv
import matplotlib.pyplot as plt
img = cv.imread('Photos/cat.jpg')

#matplotlib doesn not have any idea regarding the rgb
# plt.imshow(img)
# plt.show()

# BGR to Grayscale

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)
#we cannot convert thr grayscale to hsv directly
#we need to first convert it to the gray to bgr then hsv

# #BGR TO HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

# #BGR to lab
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow('lab', lab)

#bgr to rgb
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('rgb',rgb)


cv.waitKey(0)


plt.imshow(rgb)
plt.show()