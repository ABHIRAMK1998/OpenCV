import cv2
import numpy as np
img=cv2.imread("D:\python\mini city.png")
h,w=img.shape[:2]

src_points=np.float32([[50,50],[200,50],[50,200]])
dst_points=np.float32([[10,100],[200,50],[100,250]])
M=cv2.getAffineTransform(src_points,dst_points)
affine_img=cv2.warpAffine(img,M,(w,h))
cv2.imshow("original",img)
cv2.imshow("affine",affine_img)
cv2.waitKey(0)
cv2.destroyAllWindows()