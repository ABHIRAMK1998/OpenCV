import cv2
img=cv2.imread(r"D:\python\mini city.png") 
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
sift=cv2.SIFT_create()
keypoints,descriptors=sift.detectAndCompute(gray,None)
img=cv2.drawKeypoints(img,keypoints,None,flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
cv2.imshow("SIFT Keypoints",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

