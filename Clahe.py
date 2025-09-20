import cv2  
import numpy as np
from matplotlib import pyplot as plt
img = cv2.imread(r"D:\python\mini city.png", 0)  # FIXED path
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
cl1 = clahe.apply(img)
cv2.imshow('Original Image', img)
cv2.imshow('CLAHE Image', cl1)
# Plotting the histograms
plt.figure(figsize=(10,5))
plt.subplot(1, 2, 1)
plt.hist(img.ravel(), 256, [0,256], color='b')
plt.title('Original Histogram')
plt.xlim([0, 256])
plt.subplot(1, 2, 2)
plt.hist(cl1.ravel(), 256, [0,256], color='b')
plt.title('CLAHE Histogram')
plt.xlim([0, 256])
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()