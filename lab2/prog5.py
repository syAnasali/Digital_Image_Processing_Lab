import cv2
import numpy as np

# -------- Weighted Mean Filter Function --------
def weighted_mean_filter(gray):
    gray = gray.astype(np.int32)
    rows, cols = gray.shape
    output = np.zeros((rows, cols), dtype=np.uint8)

    for i in range(1, rows-1):
        for j in range(1, cols-1):

            value = (
                gray[i-1, j-1]*1 + gray[i-1, j]*2 + gray[i-1, j+1]*1 +
                gray[i,   j-1]*2 + gray[i,   j]*4 + gray[i,   j+1]*2 +
                gray[i+1, j-1]*1 + gray[i+1, j]*2 + gray[i+1, j+1]*1
            )

            weighted_mean = value / 16
            weighted_mean = max(0, min(255, weighted_mean))

            output[i, j] = int(weighted_mean)

    return output


# -------- Load Images --------
# img3 = cv2.imread('image3.jpg')
# img4 = cv2.imread('image4.jpg')
img3 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image3.jpg")
img4 = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab2\image4.jpg")

gray3 = cv2.cvtColor(img3, cv2.COLOR_BGR2GRAY)
gray4 = cv2.cvtColor(img4, cv2.COLOR_BGR2GRAY)


# -------- Apply Weighted Mean --------
wm3 = weighted_mean_filter(gray3)
wm4 = weighted_mean_filter(gray4)


# -------- Show Only Weighted Mean Outputs --------
cv2.imshow("Image 3 - Weighted Mean Filter", wm3)
cv2.imshow("Image 4 - Weighted Mean Filter", wm4)

cv2.waitKey(0)
cv2.destroyAllWindows()