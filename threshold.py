import cv2
img=cv2.imread("D:/python/mini city.png",0)
ret,th1=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
ret,th2=cv2.threshold(img,127,255,cv2.THRESH_BINARY_INV)
cv2.imshow("th1",th1)
cv2.imshow("th2",th2)
cv2.waitKey(0)          
cv2.destroyAllWindows()