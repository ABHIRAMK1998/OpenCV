import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png",0)
_,thresh=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
kernel=np.ones((5,5),np.uint8)  
morph_gradient=cv2.morphologyEx(thresh,cv2.MORPH_GRADIENT,kernel)
cv2.imshow("Original",img)
cv2.imshow("Thresholded",thresh)
cv2.imshow("Morphological Gradient",morph_gradient)
cv2.waitKey()
cv2.destroyAllWindows()