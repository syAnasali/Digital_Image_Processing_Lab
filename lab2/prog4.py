import cv2
import numpy as np

# -------- Mean Filter Function --------
def mean_filter(gray, k):
    gray = gray.astype(np.int32)   # avoid overflow
    rows, cols = gray.shape
    output = np.zeros((rows, cols), dtype=np.uint8)

    offset = k // 2

    for i in range(offset, rows - offset):
        for j in range(offset, cols - offset):

            total = 0

            for m in range(-offset, offset + 1):
                for n in range(-offset, offset + 1):
                    total += gray[i + m, j + n]

            mean = total / (k * k)

            # clip to valid range
            mean = max(0, min(255, mean))

            output[i, j] = int(mean)

    return output


# -------- Load Images --------
# img3 = cv2.imread('image3.jpg')
# img4 = cv2.imread('image4.jpg')
img3 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image3.jpg")
img4 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image4.jpg")

gray3 = cv2.cvtColor(img3, cv2.COLOR_BGR2GRAY)
gray4 = cv2.cvtColor(img4, cv2.COLOR_BGR2GRAY)


# -------- Apply Filters --------
mean3_3 = mean_filter(gray3, 3)
mean3_5 = mean_filter(gray3, 5)

mean4_3 = mean_filter(gray4, 3)
mean4_5 = mean_filter(gray4, 5)


# -------- Show Separate Windows --------
cv2.imshow("3x3 Mean Filter", mean3_3)
cv2.imshow("5x5 Mean Filter", mean3_5)
cv2.imshow("3x3 Mean Filter", mean4_3)
cv2.imshow("5x5 Mean Filter", mean4_5)

cv2.waitKey(0)
cv2.destroyAllWindows()