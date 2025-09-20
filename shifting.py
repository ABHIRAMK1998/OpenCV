import cv2
import numpy as np
img=cv2.imread("D:/python/mini city.png")
h,w=img.shape[:2]
M=np.float32([[1,0,100],[0,1,50]])
shifted=cv2.warpAffine(img,M,(w,h))
cv2.imshow("origianl",img)
cv2.imshow("shifted",shifted)
cv2.waitKey(0)
cv2.destroyAllWindows()