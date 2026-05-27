import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

# Global variable to store current count
current_count = 0


def get_count():
    """Return the latest detected person count."""
    return current_count


def generate_frames():
    global current_count

    prev_count = 0

    while True:
        success, frame = cap.read()
        if not success:
            break

        # Resize frame for faster processing
        frame = cv2.resize(frame, (640, 480))

        # Run YOLO detection
        results = model(frame, conf=0.7, imgsz=320)

        person_count = 0

        # Process detections
        for result in results:
            for box in result.boxes:
                # Class 0 = person
                if int(box.cls[0]) == 0:
                    person_count += 1

                    # Bounding box coordinates
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # Draw green rectangle
                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

        # Simple smoothing to reduce flickering
        if abs(person_count - prev_count) <= 1:
            display_count = person_count
        else:
            display_count = prev_count

        prev_count = display_count

        # Update global count for frontend
        current_count = display_count

        # Show count on video
        cv2.putText(
            frame,
            f"Persons: {display_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            3
        )

        # Encode frame as JPEG
        ret, buffer = cv2.imencode(".jpg", frame)
        frame_bytes = buffer.tobytes()

        # Yield frame for Flask streaming
        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame_bytes +
            b'\r\n'
        )