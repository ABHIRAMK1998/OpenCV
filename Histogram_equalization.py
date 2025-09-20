import cv2
import numpy as np
from matplotlib import pyplot as plt
img = cv2.imread(r"D:\python\mini city.png", 0)  # FIXED path
equ = cv2.equalizeHist(img)
cv2.imshow('Original Image', img)
cv2.imshow('Equalized Image', equ)
# Plotting the histograms
plt.figure(figsize=(10,5))
plt.subplot(1, 2, 1)
plt.hist(img.ravel(), 256, [0,256], color='b')
plt.title('Original Histogram')
plt.xlim([0, 256])
plt.subplot(1, 2, 2)
plt.hist(equ.ravel(), 256, [0,256], color='b')
plt.title('Equalized Histogram')
plt.xlim([0, 256])
plt.show()