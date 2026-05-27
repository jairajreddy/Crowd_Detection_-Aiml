import cv2
from ultralytics import YOLO

# Use lightweight model for speed
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

# Set smaller resolution (improves speed)
cap.set(3, 640)
cap.set(4, 480)

prev_count = 0  # for smoothing

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize frame (faster processing)
    frame_small = cv2.resize(frame, (640, 480))

    # Run YOLO (increase confidence to reduce false detection)
    results = model(frame_small, conf=0.7, imgsz=320)

    person_count = 0

    for result in results:
        for box in result.boxes:

            if int(box.cls[0]) == 0:  # person class
                person_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame_small, (x1, y1), (x2, y2), (0, 255, 0), 2)

    # Smooth count (reduce flicker)
    if abs(person_count - prev_count) <= 1:
        display_count = person_count
    else:
        display_count = prev_count

    prev_count = display_count

    # Show count
    cv2.putText(frame_small, f"Persons: {display_count}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                3)

    cv2.imshow("YOLO Stable Detection", frame_small)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()