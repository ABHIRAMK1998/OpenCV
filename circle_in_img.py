import cv2
img=cv2.imread("D:\python\mini city.png")
h,w=img.shape[:2]
cx,cy=w//2,h//2
cv2.circle(img,(cx,cy),120,(0,255,0),3)
cv2.imshow("Circle_mini",img)
cv2.waitKey(0)
cv2.destroyAllWindows()