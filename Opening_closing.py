import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png",0)
_,thresh=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
kernel=np.ones((5,5),np.uint8)
opening=cv2.morphologyEx(thresh,cv2.MORPH_OPEN,kernel)
closing=cv2.morphologyEx(thresh,cv2.MORPH_CLOSE,kernel)
cv2.imshow("Original",img)
cv2.imshow("Thresholded",thresh)
cv2.imshow("Opening",opening)
cv2.imshow("Closing",closing)
cv2.waitKey()
cv2.destroyAllWindows()
