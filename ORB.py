import cv2
img=cv2.imread("D:\python\mini city.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
orb=cv2.ORB_create()
keypoints,descriptors=orb.detectAndCompute(gray,None)
img=cv2.drawKeypoints(img,keypoints,None,flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
cv2.imshow("ORB Keypoints",img)
cv2.waitKey(0)
cv2.destroyAllWindows()