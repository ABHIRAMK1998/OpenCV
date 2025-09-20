import cv2
cap=cv2.VideoCapture(0)
bgfgbg=cv2.createBackgroundSubtractorMOG2()
while True: 
    ret,frame=cap.read()
    if not ret:
        break
    fgmask=bgfgbg.apply(frame)
    cv2.imshow("Frame",frame)
    cv2.imshow("FG Mask",fgmask)
    if cv2.waitKey(30) & 0xFF==27:
        break
cap.release()
cv2.destroyAllWindows()