import cv2 as cv

img = cv.imread('Photos/cat.jpg')
cv.imshow('cat', img)

#convert to gray
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('ggg', gray)

#blur image
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('blur', blur)

#edge cascade
canny = cv.Canny(img, 125,175)
cv.imshow('canny', canny)

#dilating the image
dilated = cv.dilate(canny, (7,7), iterations= 2)
cv.imshow('dilate', dilated)

#eroding
eroded = cv.erode(dilated,(3,3), iterations=2)
cv.imshow('erode', eroded)

#resize and crop image
resize = cv.resize(img,(500,500))
cv.imshow('resize',resize)

cropped = img[50:200, 200:400]
cv.imshow('crop', cropped)
cv.waitKey(0)