import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
cv2.ellipse(img,(250,250),(60,120),90,0,360,(0,255,0),3)
cv2.imshow("ellipse",img)
cv2.waitKey(0)
cv2.destroyAllWindows()