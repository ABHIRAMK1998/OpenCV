import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
laplacian=cv2.Laplacian(gray,cv2.CV_64F)
laplacian=cv2.convertScaleAbs(laplacian)
cv2.imshow("Laplacian",laplacian)
cv2.imshow("Original",img)
cv2.waitKey()
cv2.destroyAllWindows()