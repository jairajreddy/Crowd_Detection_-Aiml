import cv2
from ultralytics import YOLO

# Load YOLO model once
model = YOLO("yolov8n.pt")


def process_video(video_path):
    """
    Processes an uploaded video and returns crowd analytics.
    """

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        return None

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration_seconds = int(total_frames / fps)

    timeline = []          # [(time_string, count), ...]
    total_count_sum = 0
    samples = 0
    peak_count = 0
    peak_time = "00:00"

    second = 0

    while True:
        # Jump to frame corresponding to current second
        frame_number = int(second * fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

        success, frame = cap.read()
        if not success:
            break

        # Resize for faster processing
        frame = cv2.resize(frame, (640, 480))

        # Run YOLO detection
        results = model(frame, conf=0.7, imgsz=320)

        person_count = 0

        for result in results:
            for box in result.boxes:
                # Class 0 = person
                if int(box.cls[0]) == 0:
                    person_count += 1

        # Format time as MM:SS
        minutes = second // 60
        seconds = second % 60
        time_label = f"{minutes:02d}:{seconds:02d}"

        # Store timeline entry
        timeline.append({
            "time": time_label,
            "count": person_count
        })

        # Update statistics
        total_count_sum += person_count
        samples += 1

        if person_count > peak_count:
            peak_count = person_count
            peak_time = time_label

        # Move to next second
        second += 1

        # Stop when video duration is reached
        if second > duration_seconds:
            break

    cap.release()

    # Compute average crowd count
    average_count = (
        round(total_count_sum / samples, 2)
        if samples > 0 else 0
    )

    return {
        "duration": duration_seconds,
        "average_count": average_count,
        "peak_count": peak_count,
        "peak_time": peak_time,
        "timeline": timeline
    }