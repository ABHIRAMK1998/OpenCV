import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # webcam (or replace with video file)

# Read first frame
ret, frame1 = cap.read()
prvs = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)

# HSV mask for visualization
hsv = np.zeros_like(frame1)
hsv[..., 1] = 255  # full saturation

while True:
    ret, frame2 = cap.read()
    if not ret:
        break

    next = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    # Calculate dense optical flow
    flow = cv2.calcOpticalFlowFarneback(prvs, next, None,
                                        0.5, 3, 15, 3, 5, 1.2, 0)

    # Convert flow to magnitude and angle
    mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1])

    # Encode optical flow into HSV image
    hsv[..., 0] = ang * 180 / np.pi / 2    # Hue → direction
    hsv[..., 2] = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)  # Value → magnitude

    # Convert HSV to BGR for display
    bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    cv2.imshow('Dense Optical Flow (Farnebäck)', bgr)

    # Update previous frame
    prvs = next

    if cv2.waitKey(30) & 0xFF == 27:  # ESC key to exit
        break

cap.release()
cv2.destroyAllWindows()
