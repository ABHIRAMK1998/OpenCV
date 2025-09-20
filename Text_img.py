import cv2
import numpy as np
img=np.zeros((500,500,3),dtype="uint8")
cv2.putText(img=img,org=(200,250),text="OpenCV",fontFace=cv2.FONT_HERSHEY_COMPLEX,fontScale=1,color=(0,255,0),thickness=3)
cv2.imshow("text",img)
cv2.waitKey(0)
cv2.destroyAllWindows()