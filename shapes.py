import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
cv2.rectangle(img,(100,100),(400,400),(255,255,255),-1)
cv2.circle(img,(250,250),100,(0,0,255),-1)
cv2.imshow("Shapes",img)
cv2.imwrite("D:/python/shapes.png",img)
cv2.waitKey(0)
cv2.destroyAllWindows()