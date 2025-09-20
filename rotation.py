import cv2
import numpy as np
img=cv2.imread("D:/python/mini city.png")
h,w=img.shape[:2]
center=(w//2,h//2)
M=cv2.getRotationMatrix2D(center=center,angle=45,scale=1)
rotated=cv2.warpAffine(img,M,(w,h))
cv2.imshow("rotated",rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()

