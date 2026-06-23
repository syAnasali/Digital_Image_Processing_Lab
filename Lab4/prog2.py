import cv2
import numpy as np
import math

# Read image
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab4\image2.png")
img = img.astype('float32') / 255.0

rows, cols, _ = img.shape

# Create HSI image
hsi = np.zeros((rows, cols, 3), dtype='float32')

for i in range(rows):
    for j in range(cols):
        b, g, r = img[i, j]

        # Intensity
        I = (r + g + b) / 3

        # Saturation
        min_rgb = min(r, g, b)
        if (r + g + b) == 0:
            S = 0
        else:
            S = 1 - (3 * min_rgb / (r + g + b))

        # Hue
        num = 0.5 * ((r - g) + (r - b))
        den = math.sqrt((r - g)**2 + (r - b) * (g - b))

        if den == 0:
            H = 0
        else:
            theta = math.degrees(math.acos(num / den))
            if b <= g:
                H = theta
            else:
                H = 360 - theta

        hsi[i, j] = [H / 360, S, I]

# Convert to displayable format
hsi_display = (hsi * 255).astype(np.uint8)

cv2.imshow("HSI Image", hsi_display)
cv2.waitKey(0)
cv2.destroyAllWindows()