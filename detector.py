import time
import cv2
from ultralytics import YOLO


def main():
    # Lightweight YOLOv8 Nano model (runs fast on CPU)
    model = YOLO("yolov8n.pt")

    print("\n=== CodeAlpha Task 3: Object Detection & Tracking ===")
    print("1. Live Webcam")
    print("2. Video File")
    choice = input("Choose source (1 or 2): ").strip()

    if choice == "2":
        video_path = input("Enter full video file path: ").strip().strip('"')
        cap = cv2.VideoCapture(video_path)
    else:
        cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open video source.")
        return

    print("Running... Press 'q' inside the video window to quit.")
    prev_time = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Run YOLOv8 object detection + ByteTrack tracking
        results = model.track(frame, persist=True, tracker="bytetrack.yaml", conf=0.45, verbose=False)
        annotated_frame = results[0].plot()

        # Count detected objects in current frame
        boxes = results[0].boxes
        object_count = len(boxes) if boxes is not None else 0

        # Calculate FPS
        curr_time = time.time()
        fps = 1.0 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0.0
        prev_time = curr_time

        # Overlay HUD (FPS & Object Count)
        cv2.rectangle(annotated_frame, (10, 10), (260, 82), (15, 23, 42), -1)
        cv2.putText(
            annotated_frame,
            f"FPS: {fps:.1f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (34, 197, 94),
            2,
        )
        cv2.putText(
            annotated_frame,
            f"Objects: {object_count}",
            (20, 72),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (56, 189, 248),
            2,
        )

        cv2.imshow("CodeAlpha - Object Detection & Tracking (YOLOv8)", annotated_frame)

        # Quit on 'q' key
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()