import cv2
import numpy as np
from matplotlib import pyplot as plt
img = cv2.imread(r"D:\python\mini city.png", 0)  # FIXED path
histr = cv2.calcHist([img],[0],None,[256],[0,256])
plt.plot(histr)
plt.title('Grayscale Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Number of Pixels')
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows() 