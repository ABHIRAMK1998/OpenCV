import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,thresh=cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
kernel=np.ones((5,5),np.uint8)
erosion=cv2.erode(thresh,kernel,iterations=1)
dilation=cv2.dilate(thresh,kernel,iterations=1)
cv2.imshow("Original",img)
cv2.imshow("Thresholded",thresh)
cv2.imshow("Erosion",erosion)
cv2.imshow("Dilation",dilation)
cv2.waitKey()
cv2.destroyAllWindows()
