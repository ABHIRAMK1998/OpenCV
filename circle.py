import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
cx,cy=250,250
cv2.circle(img,(cx,cy),120,(255,0,0),3)
cv2.circle(img,(250,250),60,(0,255,0),-1)
cv2.circle(img,(360,140),70,(0,0,255),15)
cv2.imshow("circle",img)
cv2.waitKey(0)
cv2.destroyAllWindows()