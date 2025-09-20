import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
pts=np.array([[100,250],[150,200],[200,180],[250,200],[300,250],[250,300],[200,320],[150,300]])
cv2.fillPoly(img,[pts],(255,255,255))
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)
contours,_=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    if len(c)>=5:
        ellipse=cv2.fitEllipse(c)
        cv2.ellipse(img,ellipse,(0,255,0),2)
cv2.imshow("Ellipse Fitting",img)
cv2.imwrite("D:/python/ellipse_fitting.png",img)    
cv2.waitKey(0)
cv2.destroyAllWindows()