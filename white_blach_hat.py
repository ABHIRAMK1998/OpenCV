import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png",0)
kernel=np.ones((5,5),np.uint8)
_,thresh=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
white_hat=cv2.morphologyEx(thresh,cv2.MORPH_TOPHAT,kernel)
black_hat=cv2.morphologyEx(thresh,cv2.MORPH_BLACKHAT,kernel)
cv2.imshow("Original",img)
cv2.imshow("Thresholded",thresh)
cv2.imshow("White Hat",white_hat)
cv2.imshow("Black Hat",black_hat)
cv2.waitKey()
cv2.destroyAllWindows()