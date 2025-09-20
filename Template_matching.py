import cv2
img=cv2.imread(r"D:\python\mini city.png")
template=cv2.imread(r"D:\python\car.png",0)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
res=cv2.matchTemplate(gray,template,cv2.TM_CCOEFF_NORMED)
min_val,max_val,min_loc,max_loc=cv2.minMaxLoc(res)
top_left=max_loc
h,w=template.shape
bottom_right=(top_left[0]+w,top_left[1]+h)
cv2.rectangle(img,top_left,bottom_right,(0,255,0),2)
cv2.imshow("Template Matching",img)
cv2.waitKey(0)
cv2.destroyAllWindows()