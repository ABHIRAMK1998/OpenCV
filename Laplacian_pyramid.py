import cv2
import numpy as np

img = cv2.imread(r"D:\python\mini city.png", 0)  # FIXED path
G = img.copy()
gp = [G]

# Gaussian Pyramid
for i in range(6):
    G = cv2.pyrDown(G)
    gp.append(G)

# Laplacian Pyramid
lp = []
for i in range(5, 0, -1):
    GE = cv2.pyrUp(gp[i])
    GE = cv2.resize(GE, (gp[i-1].shape[1], gp[i-1].shape[0]))  # FIXED resize
    L = cv2.subtract(gp[i-1], GE)
    lp.append(L)

cv2.imshow("Original Image", img)
for i, l in enumerate(lp):
    cv2.imshow("Laplacian Level " + str(i+1), l)

cv2.waitKey(0)
cv2.destroyAllWindows()
