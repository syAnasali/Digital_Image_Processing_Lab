#7. Bit-plane slicing (input image 18)
# i. Output – images of bit plane 1,2,3,4,5,6,7,8
# ii. Reconstruct the image from bit plane images 5,6,7,8

import cv2
import numpy as np

# img = cv2.imread("Input Images/18.jpg", 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\18.jpg",0)

if img is not None:
    planes = []

    # Extract bit planes 1 to 8
    for i in range(8):
        plane = ((img >> i) & 1) * 255
        plane = plane.astype(np.uint8)
        planes.append(plane)
        cv2.imshow(f"Bit Plane {i+1}", planes[i])

    # Reconstruct using bit planes 5,6,7,8
    recon = np.zeros_like(img)

    for i in range(4, 8):
        recon += ((img >> i) & 1) << i

    cv2.imshow("Reconstructed (Planes 5-8)", recon)

    cv2.waitKey(0)
    cv2.destroyAllWindows()