import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
points=np.array([[100,100],[400,100],[250,250]],np.int32)
points=points.reshape(-1,1,2)
cv2.polylines(img,[points],True,(0,255,0),3)
cv2.imshow("Triangle",img)
cv2.waitKey(0)
cv2.destroyAllWindows()