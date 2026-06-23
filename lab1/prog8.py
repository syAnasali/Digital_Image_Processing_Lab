import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# Load image
# img = cv2.imread(path, 0)
img = cv2.imread(r"C:\Users\atalh\Desktop\Study Material\DIP LAB\Lab1\Input Images\19.png",0)

# Histogram
hist = np.bincount(img.flatten(), minlength=256)

plt.figure(figsize=(8,5))

plt.plot(hist, color='#4aa3df', linewidth=1.5)

#Fill
plt.fill_between(range(256), hist, color='#6ec1e4', alpha=0.85)

#Vertical grid 
plt.grid(axis='x', linestyle='-', linewidth=0.5, color='#cccccc', alpha=0.5)


ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.set_facecolor('#f9f9f9')

plt.title("Histogram Graph")
plt.xlabel("Gray Level")
plt.ylabel("No. of Pixels")

plt.tight_layout()
plt.show()