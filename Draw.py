import cv2
import numpy as np

img=np.zeros((500,500,3),dtype="uint8")
line_img=img.copy()
cv2.line(line_img,(0,250),(500,250),(0,0,255),3)
rect_img=img.copy()
cv2.rectangle(rect_img,(0,0),(250,250),(0,0,255),3)
cv2.imshow("rectangle",rect_img)
cv2.imshow("line",line_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
