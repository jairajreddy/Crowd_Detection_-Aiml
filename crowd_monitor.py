import cv2
from ultralytics import YOLO
import datetime

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

entered = 0
exited = 0

log_file = open("crowd_statistics.txt", "a")

while True:

    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    person_count = 0

    for result in results:
        boxes = result.boxes

        for box in boxes:

            cls = int(box.cls[0])

            if cls == 0:   # person class
                person_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1,y1),(x2,y2),(0,255,0),2)

    if person_count <= 3:
        density = "LOW"
        color = (0,255,0)

    elif person_count <= 7:
        density = "MEDIUM"
        color = (0,255,255)

    else:
        density = "HIGH"
        color = (0,0,255)