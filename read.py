import cv2 as cv

# #read images
# img = cv.imread('Photos/cat.jpg')

# #this  shows the images
# cv.imshow('cat', img)

#reading videos
capture = cv.VideoCapture('Videos/dog.mp4')
#we have to use while loops and read it by frame
while True:
    isTrue, frame = capture.read()
    
    cv.imshow('Video', frame)
    #0xFF==ord('d') this tell that if the key d is press then it breaks the loop

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()

#This function put this in infinte amout of time
# cv.waitKey(0)