import os
import cv2
import numpy as np
from ultralytics import YOLO

# Load YOLO model once
model = YOLO("yolov8n.pt")


def generate_heatmap(video_path):
    """
    Generate a heatmap showing where people appeared most often.
    Returns the saved heatmap image path.
    """

    # Create output folder
    output_dir = os.path.join("static", "heatmaps")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "heatmap.png")

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None

    heatmap = None
    frame_index = 0
    sample_interval = 10  # Process every 10th frame for speed

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame_index += 1

        # Skip frames to improve speed
        if frame_index % sample_interval != 0:
            continue

        # Resize frame
        frame = cv2.resize(frame, (640, 480))

        # Initialize heatmap array once
        if heatmap is None:
            heatmap = np.zeros((480, 640), dtype=np.float32)

        # Run YOLO
        results = model(frame, conf=0.7, imgsz=320)

        # Mark center points of detected persons
        for result in results:
            for box in result.boxes:
                if int(box.cls[0]) == 0:  # person
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # Center point of bounding box
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2

                    # Draw filled circle on heatmap
                    cv2.circle(heatmap, (cx, cy), 25, 1, -1)

    cap.release()

    if heatmap is None:
        return None

    # Normalize heatmap
    heatmap = cv2.GaussianBlur(heatmap, (0, 0), 15)
    heatmap = cv2.normalize(
        heatmap,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    ).astype(np.uint8)

    # Apply color map
    colored_heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    # Save image
    cv2.imwrite(output_path, colored_heatmap)

    # Return relative path for HTML
    return "heatmaps/heatmap.png"