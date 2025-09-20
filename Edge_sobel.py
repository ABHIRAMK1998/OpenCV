import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png",0)
sobelx=cv2.Sobel(img,cv2.CV_64F,1,0,ksize=5)
sobely=cv2.Sobel(img,cv2.CV_64F,0,1,ksize=5)
sobel_combined=cv2.bitwise_or(sobelx.astype(np.uint8),sobely.astype(np.uint8))
cv2.imshow("Sobel X",sobelx)
cv2.imshow("Sobel Y",sobely)        
cv2.imshow("Sobel Combined",sobel_combined)
cv2.imshow("Original",img)
cv2.waitKey()
cv2.destroyAllWindows()