import cv2
import numpy as np
img=cv2.imread("D:/python/mini city.png")
h,w=img.shape[:2]
src_points=np.float32([[50, 50], [400, 50], [50, 300], [400, 300]])
dst_points=np.float32([[10, 100], [w-10, 50], [100, h-100], [w-100, h-50]])
M=cv2.getPerspectiveTransform(src_points,dst_points)
perspective_img=cv2.warpPerspective(img,M,(w,h))
cv2.imshow("original",img)
cv2.imshow("perspective",perspective_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
