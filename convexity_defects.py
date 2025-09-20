import cv2
import numpy as np  
img=np.zeros((500,500,3),dtype="uint8")
pts=np.array([[200,100],[250,200],[300,100],[350,200],[300,300],
                [200,300],[150,200]],np.int32)
cv2.fillPoly(img,[pts],(255,255,255))   
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)
contours,_=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    hull=cv2.convexHull(c, returnPoints=False)
    defects=cv2.convexityDefects(c,hull)
    if defects is not None:
        for i in range(defects.shape[0]):
            s,e,f,d=defects[i,0]
            start=tuple(c[s][0])
            end=tuple(c[e][0])
            far=tuple(c[f][0])
            cv2.line(img,start,end,(0,255,0),2)
            cv2.circle(img,far,5,(0,0,255),-1)  
cv2.imshow("Convexity Defects",img)
cv2.imwrite("D:/python/convexity_defects.png",img)
cv2.waitKey(0)  
cv2.destroyAllWindows()