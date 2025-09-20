import cv2

img=cv2.imread("D:\python\mini city.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
resized=cv2.resize(img,(300,200))
cropped=img[200:500,100:1000]
rotated=cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
flip_h=cv2.flip(img,0)
flip_v=cv2.flip(img,1)

cv2.imshow("Mini city", img)
cv2.imshow("Gray",gray)
cv2.imshow("resized",resized)
cv2.imshow("cropped",cropped)
cv2.imshow("rotated",rotated)
cv2.imshow("flip_h",flip_h)
cv2.imshow("flip_v",flip_v)
cv2.imwrite(r"D:\python\gray.jpg",gray)

cv2.waitKey(0)              
cv2.destroyAllWindows() 
