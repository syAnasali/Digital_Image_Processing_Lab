import cv2
import numpy as np

# -------- Median Filter Function --------
def median_filter(gray, k):
    rows, cols = gray.shape
    output = np.zeros((rows, cols), dtype=np.uint8)
    
    offset = k // 2

    for i in range(offset, rows - offset):
        for j in range(offset, cols - offset):
            window = []

            for x in range(-offset, offset + 1):
                for y in range(-offset, offset + 1):
                    window.append(gray[i + x, j + y])

            window.sort()
            output[i, j] = window[len(window)//2]

    return output


# -------- Load Images --------
# img3 = cv2.imread('image3.jpg')
# img4 = cv2.imread('image4.jpg')
img3 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image3.jpg")
img4 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image4.jpg")

gray3 = cv2.cvtColor(img3, cv2.COLOR_BGR2GRAY)
gray4 = cv2.cvtColor(img4, cv2.COLOR_BGR2GRAY)


# -------- Apply Filters --------
median3_3 = median_filter(gray3, 3)
median3_5 = median_filter(gray3, 5)

median4_3 = median_filter(gray4, 3)
median4_5 = median_filter(gray4, 5)


# -------- Show in Separate Windows --------
cv2.imshow("3x3 Median Filter", median3_3)
cv2.imshow("5x5 Median Filter", median3_5)
cv2.imshow("3x3 Median Filter", median4_3)
cv2.imshow("5x5 Median Filter", median4_5)

cv2.waitKey(0)
cv2.destroyAllWindows()