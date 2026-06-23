# import cv2
# import numpy as np
# img=cv2.imread('image3.jpg') #Image path
# gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# rows, cols= gray.shape
# output=np.zeros((rows, cols), dtype=np.uint8)

# #Apply 5X5 mean filter

# for i in range (2, rows-2):
#     for j in range (2, cols-2):
    
#      window= [gray[i-2,j-2], gray[i-2, j-1], gray[i-2,j], gray[i-2, j+1], gray[i-2,j+2],
#                  gray[i-1,j-2], gray[i-1,j-1], gray[i-1,j], gray[i-1,j+1], gray[i-1,j+2],
#                  gray[i,j-2], gray[i,j-1], gray[i,j], gray[i,j+1], gray[i,j+2],
#                  gray[i+1,j-2], gray[i+1,j-1], gray[i+1,j], gray[i+1,j+1], gray[i+1,j+2],
#                  gray[i+2,j-2], gray[i+2,j-1], gray[i+2,j], gray[i+2,j+1], gray[i+2,j+2]]
        
#         #Mean
#     mean = sum(window) /25

# #assign value
#     output[i , j] = int (mean)

# #show images

# cv2.imshow("Original Image", gray)
# cv2.imshow("5X5 Mean filtered Image", output)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



import cv2
import numpy as np

# Read image
img = cv2.imread('image3.jpg')

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 🔥 IMPORTANT: convert to int to avoid overflow
gray = gray.astype(np.int32)

rows, cols = gray.shape

# Output image
output = np.zeros((rows, cols), dtype=np.uint8)

# Apply 5x5 mean filter
for i in range(2, rows - 2):
    for j in range(2, cols - 2):

        mean = 0

        # 5x5 window
        for m in range(-2, 3):
            for n in range(-2, 3):
                mean += gray[i + m, j + n]

        mean = mean / 25

        # Clip values to 0–255
        if mean < 0:
            mean = 0
        elif mean > 255:
            mean = 255

        output[i, j] = int(mean)

# Show images
cv2.imshow("Original Image", gray.astype(np.uint8))
cv2.imshow("5x5 Mean Filtered Image", output)

cv2.waitKey(0)
cv2.destroyAllWindows()