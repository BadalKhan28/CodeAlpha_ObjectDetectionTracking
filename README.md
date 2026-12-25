# Real-Time Object Detection & Tracking (YOLOv8 + ByteTrack)

**CodeAlpha Artificial Intelligence Internship — Task 3**

A real-time **Object Detection and Tracking** application built with **Python**, **OpenCV**, and **Ultralytics YOLOv8** integrated with **ByteTrack**. It supports both live webcam feeds and video files, assigning unique tracking IDs to detected objects while displaying live FPS and object counts.

---

## Features

- **Real-Time Object Detection:** Uses lightweight `yolov8n.pt` (Nano) for fast, accurate inference on CPU.
- **Multi-Object Tracking:** Integrated **ByteTrack** assigns persistent unique IDs to moving objects across frames.
- **Live HUD Overlay:** Displays real-time **FPS (Frames Per Second)** and **detected object count** directly on the video feed.
- **Flexible Input Sources:** Supports both **Live Webcam** and **local video files**.
- **Clean Exit:** Press `q` inside the video window to stop cleanly.

---

## Tech Stack

- **Language:** Python 3
- **Computer Vision:** OpenCV (`opencv-python`)
- **Deep Learning / Detection:** Ultralytics YOLOv8 (`ultralytics`)
- **Tracking Algorithm:** ByteTrack

---

## Installation & Running Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the detector:**
   ```bash
   python detector.py
   ```

3. **Choose source:**
   - Enter `1` for **Live Webcam**
   - Enter `2` for **Video File** (and paste the file path)
   - Press `q` in the video window to quit.

---

## Project Structure

```text
CodeAlpha_ObjectDetectionTracking/
├── detector.py             # Main detection & tracking script
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## Author

**Badal Khan**  
BS Artificial Intelligence Student | CodeAlpha AI Intern  
Built for **CodeAlpha Artificial Intelligence Internship — Task 3**