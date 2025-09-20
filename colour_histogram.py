import cv2
import numpy as np
from matplotlib import pyplot as plt
img = cv2.imread(r"D:\python\mini city.png")
color = ('b','g','r')
for i,col in enumerate(color):
    histr = cv2.calcHist([img],[i],None,[256],[0,256])
    plt.plot(histr,color = col)
    plt.xlim([0,256])
plt.title('Color Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Number of Pixels')  
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()