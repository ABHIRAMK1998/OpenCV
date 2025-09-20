import cv2
import numpy as np
img=cv2.imread(r"D:\python\mini city.png") 
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
lower=np.array([0,50,50])
upper=np.array([10,255,255])
mask=cv2.inRange(hsv,lower,upper)
res=cv2.bitwise_and(img,img,mask=mask)
cv2.imshow("Original",img)
cv2.imshow("Mask",mask)
cv2.imshow("Result",res)
cv2.waitKey(0)
cv2.destroyAllWindows()