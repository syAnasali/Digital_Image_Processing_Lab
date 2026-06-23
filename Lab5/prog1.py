# # In Figure 1, a basic Local Binary Pattern (LBP) operator is depicted. At each pixel location, calculate the new intensity value based on the following steps. Take 8 neighboring pixel values at radius 1. Compare the intensity value of each neighboring pixel with the center pixel, if I_n=>I_c, then I_n=1 otherwise I_n=0. Take the decimal value and replace it as the new intensity value at the center pixel location. Apply this operator on “image2.jpg”.


# Local binary pattern is a description used in image processing . It converts a pixel's neighbouring into a binary number.

# Steps to apply, LBP operator

# At each pixel(except border pixels)

# 1. Take the center pixel value(li)
# 2. Take 8 neighbouring pixels(ln) at radius = 1(3x3 window)
# 3. Compare each neighbour with center pixel
#     If ln>=lc -> 1 else -> 0

# 4. Arrange binary values in a fixed order (clockwise starting from topleft )
# 5. convert binary number - > decimal
# 6. replace center pixel with this decimal value

# Example : given 3x3 window 
# 50 80 60
# 45 (70) 90 ---> 70 center pixel=7 
# 55 65 85

# Step 1: Comapre neighbours
# 50<70 -> 0
# 80>=70 -> 1
# 60<70 -> 0
# 90>=70 -> 1

# 25 >= 70 ->1
# 69 < 70 ->0
# 55 < 70 ->0
# 45 < 70 ->0

# Step 2: Binary pattern (clockwise)

# 0 1 0
# 0   1  -->  01011000
# 0 0 1

# Step 3: Convert to decimal                #LBP is widely used in: facial recognition, texture classification,
# decimal value= 88

# import cv2
# import numpy as np
# import math

# # Read image
# img = cv2.imread('image1.png')

# #get dimensions
# h,w = img.shape

# #output image
# lbp = np.zeros((h,w), dtype= np.uint8)

# #apply lbp
# for i in range(1, h-1):

#     for j in range(1, w-1):

#         center = img[i, j]

#         binary = [ 1 if img [i-1, j-1] >= center else 0, 
#                   1 if img [i-1, j] >= center else 0, 
#                   1 if img [i-1, j+1] >= center else 0, 
#                   1 if img [i, j-1] >= center else 0, 
#                   1 if img [i+1, j+1] >= center else 0, 
#                   1 if img [i+1, j] >= center else 0, 
#                   1 if img [i+1, j-1] >= center else 0, 
#                   1 if img [i, j-1] >= center else 0, ]
        
#         #convert binary to decimal

#         value = 0

#         for k in range(8):
#             value+=binary[k]*(2**(7-k))
#             lbp[i , j]= value

# #result

# cv2.imshow("Original", img)
# cv2.imshow("LBP Image", lbp)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import cv2
# import numpy as np

# # Read image
# img = cv2.imread('image1.jpg')

# # Get dimensions
# h, w, _= img.shape

# # Output image
# lbp = np.zeros((h, w), dtype=np.uint8)

# # Apply LBP
# for i in range(1, h-1):
#     for j in range(1, w-1):

#         center = img[i, j]

#         binary = [
#             1 if img[i-1, j-1] >= center else 0,
#             1 if img[i-1, j]   >= center else 0,
#             1 if img[i-1, j+1] >= center else 0,
#             1 if img[i, j+1]   >= center else 0,
#             1 if img[i+1, j+1] >= center else 0,
#             1 if img[i+1, j]   >= center else 0,
#             1 if img[i+1, j-1] >= center else 0,
#             1 if img[i, j-1]   >= center else 0
#         ]

#         value = 0
#         for k in range(8):
#             value += binary[k] * (2**(7-k))

#         lbp[i, j] = value

# # Show result
# cv2.imshow("Original", img)
# cv2.imshow("LBP Image", lbp)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


import cv2
import numpy as np

# Read image
# img = cv2.imread('image2.jpg')
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab5\image2.jpg")

# Get dimensions (ignore channels)
h, w, _ = img.shape

# Output image
lbp = np.zeros((h, w), dtype=np.uint8)

# Apply LBP
for i in range(1, h-1):
    for j in range(1, w-1):

        center = np.mean(img[i, j])   # convert BGR → single value

        neighbors = [
            np.mean(img[i-1, j-1]),
            np.mean(img[i-1, j]),
            np.mean(img[i-1, j+1]),
            np.mean(img[i, j+1]),
            np.mean(img[i+1, j+1]),
            np.mean(img[i+1, j]),
            np.mean(img[i+1, j-1]),
            np.mean(img[i, j-1])
        ]

        binary = [1 if n >= center else 0 for n in neighbors]

        value = 0
        for k in range(8):
            value += binary[k] * (2**(7-k))

        lbp[i, j] = value

# Show result
cv2.imshow("Original", img)
cv2.imshow("LBP Image", lbp)
cv2.waitKey(0)
cv2.destroyAllWindows()