import cv2
import numpy as np
from deep_sort_realtime.deepsort_tracker import DeepSort

# Paths to YOLO files
weights_path = "D:\python\Yolo_project\yolov3.weights"
config_path = "D:\python\Yolo_project\yolov3.cfg"
names_path = "D:\python\Yolo_project\coco.names"

# Load YOLO
net = cv2.dnn.readNet(weights_path, config_path)
with open(names_path, "r") as f:
    classes = [line.strip() for line in f.readlines()]

# Initialize Deep SORT with tuned parameters
tracker = DeepSort(
    max_age=50,             # allow longer gaps before a track is deleted
    n_init=3,               # require 3 hits before assigning an ID
    max_iou_distance=0.9,   # more forgiving when objects overlap
    embedder="mobilenet",   # lightweight appearance embedder
    half=True               # use half precision if supported
)

# Video input
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    (H, W) = frame.shape[:2]

    # YOLO preprocessing
    blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416),
                                 swapRB=True, crop=False)
    net.setInput(blob)
    layer_names = net.getUnconnectedOutLayersNames()
    outputs = net.forward(layer_names)

    detections = []
    conf_threshold = 0.5  # filter weak detections
    nms_threshold = 0.4   # suppress overlapping boxes

    boxes, confidences, class_ids = [], [], []
    for output in outputs:
        for detection in output:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]

            if confidence > conf_threshold:
                box = detection[0:4] * np.array([W, H, W, H])
                (centerX, centerY, width, height) = box.astype("int")
                x = int(centerX - (width / 2))
                y = int(centerY - (height / 2))

                boxes.append([x, y, int(width), int(height)])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    # Apply Non-Maximum Suppression
    idxs = cv2.dnn.NMSBoxes(boxes, confidences, conf_threshold, nms_threshold)

    if len(idxs) > 0:
        for i in idxs.flatten():
            (x, y, w, h) = boxes[i]
            conf = confidences[i]
            cls = class_ids[i]

            detections.append(([x, y, w, h], conf, cls))

    # Deep SORT tracking
    tracks = tracker.update_tracks(detections, frame=frame)

    # Draw results
    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        ltrb = track.to_ltrb()  # left, top, right, bottom
        x1, y1, x2, y2 = map(int, ltrb)

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f"ID {track_id}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("YOLO + Deep SORT Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
cv2.destroyAllWindows()
