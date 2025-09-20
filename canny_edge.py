import cv2
img=cv2.imread("D:\python\mini city.png",0)
edges=cv2.Canny(img,100,200)
cv2.imshow("Canny Edges",edges)
cv2.imshow("Original",img)
cv2.waitKey()
cv2.destroyAllWindows()