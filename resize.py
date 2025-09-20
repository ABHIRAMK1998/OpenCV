import cv2
import numpy as np
img=cv2.imread(r"D:\python\car.png")
h,w=img.shape[:2]
fx=0.5
fy=0.5
M=np.float32([[fx,0,0],[0,fy,0]])
resized=cv2.warpAffine(img,M,(int (fx*w),int (fy*h)))
cv2.imshow("resized",resized)
cv2.imshow("Original",img)
cv2.imwrite(r"D:\python\resized_car.png",resized)
cv2.waitKey()
cv2.destroyAllWindows()
 