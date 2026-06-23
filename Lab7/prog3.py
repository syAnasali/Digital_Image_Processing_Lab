import cv2
import numpy as np

# img = cv2.imread("image2.jpg")
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab7\image2.jpg")

# 1. Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Histogram Equalization
equalized = cv2.equalizeHist(gray)

# 3. Blur (reduce noise)
blur = cv2.GaussianBlur(equalized, (5, 5), 0)

# 4. Sharpening (Unsharp masking)
sharpened = cv2.addWeighted(equalized, 1.5, blur, -0.5, 0)

# 5. Edge Detection
edges = cv2.Canny(sharpened, 50, 150)

# 6. Dilation (connect edges)
kernel = np.ones((3, 3), np.uint8)
dilated = cv2.dilate(edges, kernel, iterations=1)

# 7. Find contours
contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Sort by area
contours = sorted(contours, key=cv2.contourArea, reverse=True)

# Find plate-like region
for cnt in contours[:10]:
    x, y, w, h = cv2.boundingRect(cnt)

    # Basic filtering
    if w > 60 and h > 20:
        plate = img[y:y+h, x:x+w]
        cv2.imshow("Possible Plate", plate)
        break

# Show steps
cv2.imshow("Original", img)
cv2.imshow("Equalized", equalized)
cv2.imshow("Edges", edges)
cv2.imshow("Dilated", dilated)

cv2.waitKey(0)
cv2.destroyAllWindows()