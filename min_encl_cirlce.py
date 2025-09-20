import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
pts=np.array([[100,200], [200,100], [300,200], [200,300]])
cv2.fillPoly(img,[pts],(255,255,255))
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)
contours,_=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    (x,y),radius=cv2.minEnclosingCircle(c)
    center=(int(x),int(y))
    radius=int(radius)
    cv2.circle(img,center,radius,(0,255,0),2)   
cv2.imshow("Min Enclosing Circle",img)
cv2.waitKey(0)
cv2.destroyAllWindows()