import cv2
import numpy as np  
img=np.zeros((500,500,3),dtype="uint8")
cv2.rectangle(img,(100,100),(400,400),(255,255,255),-1)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)[1]
contours,heirarchy=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    x,y,w,h=cv2.boundingRect(c)
    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
cv2.imshow("Bounding Rect",img)
cv2.imwrite("D:/python/bounding_rect.png",img)
cv2.waitKey(0)
cv2.destroyAllWindows()