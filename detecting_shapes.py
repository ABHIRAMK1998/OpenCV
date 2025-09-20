import cv2
import numpy as np  
img=np.zeros((500,500,3),dtype="uint8")
pts1 = np.array([[100,100],[200,100],[150,200]])  # triangle
pts2 = np.array([[300,100],[400,100],[400,200],[300,200]])  # rectangle
cv2.fillPoly(img,[pts1],(255,255,255))  
cv2.fillPoly(img,[pts2],(255,255,255)) 
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)    
_,thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY)
contours,_=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    epsilon=0.02*cv2.arcLength(c,True)
    approx=cv2.approxPolyDP(c,epsilon,True)
    cv2.drawContours(img,[approx],0,(0,255,0),2)
    vertices=len(approx)
    if vertices==3:
        shape="Triangle"
    elif vertices==4:
        shape="Quadrilateral"
    elif vertices==5:
        shape="Pentagon"
    elif vertices==6:
        shape="Hexagon"
    else:
        shape="Circle"
    x,y=approx.ravel()[0],approx.ravel()[1]
    cv2.putText(img,shape,(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)
cv2.imshow("Detected Shapes",img)
cv2.imwrite("D:/python/detected_shapes.png",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
    