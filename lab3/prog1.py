import cv2
import numpy as np

# -------- Weighted Mean Filter Function --------
def weighted_mean_filter(gray):
    rows, cols = gray.shape
    output = np.zeros((rows, cols), dtype=np.uint8)

    for i in range(1, rows-1):
        for j in range(1, cols-1):
            value = (
                gray[i-1, j-1] * 0 + gray[i-1, j] * 1 + gray[i-1, j+1] * 0 +
                gray[i, j-1] * 1   + gray[i, j] * 2   + gray[i, j+1] * 1 +
                gray[i+1, j-1] * 0 + gray[i+1, j] * 1 + gray[i+1, j+1] * 0
            )

            output[i, j] = int(value / 4)

    return output


# -------- Load Images --------
# img1 = cv2.imread('image3.jpg')   # Filtered Image 1
img1 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab3\image3.jpg")
# img2 = cv2.imread('image2.jpg')   # Filtered Image 2
img2 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab3\image2.jpg")

gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)


# -------- Apply Filter --------
filtered1 = weighted_mean_filter(gray1)
filtered2 = weighted_mean_filter(gray2)


# -------- Show Only Filtered Images --------
cv2.imshow("Filtered Image 1", filtered1)
cv2.imshow("Filtered Image 2", filtered2)

cv2.waitKey(0)
cv2.destroyAllWindows()