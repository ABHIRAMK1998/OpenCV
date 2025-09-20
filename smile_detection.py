import cv2
smile_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_smile.xml")
video=cv2.VideoCapture(0)
while True:
    ret,frame=video.read()
    if not ret:
        break
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    smiles=smile_cascade.detectMultiScale(gray,1.8,20)
    for (x,y,w,h) in smiles:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame,"Smiling",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)
    cv2.imshow("Smile Detection",frame)
    if cv2.waitKey(30) & 0xFF==27:
        break
video.release()
cv2.destroyAllWindows()