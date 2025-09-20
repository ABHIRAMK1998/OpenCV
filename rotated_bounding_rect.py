import cv2
import numpy as np  
img=np.zeros((500,500,3),dtype="uint8")
pts=np.array([[100,200], [200,100], [300,200], [200,300]])
cv2.fillPoly(img,[pts],(255,255,255))
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)
contours,_=cv2.findContours(thresh[1],cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    rect=cv2.minAreaRect(c)
    box=cv2.boxPoints(rect)
    box = box.astype(np.int32)

    cv2.drawContours(img,[box],0,(0,255,0),2)
cv2.imshow("Rotated Bounding Rect",img)
cv2.imwrite("D:/python/rotated_bounding_rect.png",img)
cv2.waitKey(0)  
cv2.destroyAllWindows()