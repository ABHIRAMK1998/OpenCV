import cv2
img=cv2.imread("D:\python\mini city.png")
lower_reso=cv2.pyrDown(img)
higher_reso=cv2.pyrUp(lower_reso)
cv2.imshow("Original",img)
cv2.imshow("Lower Resolution",lower_reso)
cv2.imshow("Higher Resolution",higher_reso)
cv2.waitKey()
cv2.destroyAllWindows()