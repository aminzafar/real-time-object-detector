# Real-time Object Detector

A live object detection app powered by [YOLOv8](https://github.com/ultralytics/ultralytics).
Points your webcam at the world and draws labeled bounding boxes around everything it recognizes in real time —
people, laptops, phones, bottles, chairs, and 75 more object classes from the COCO dataset.

---
<!-- 
## Demo

![App demo](assets/demo.gif)

--- -->

## Features

- Real-time detection at live webcam frame rate
- Bounding boxes with class labels and confidence scores
- Live FPS counter and object count overlay
- Detects 80 object classes out of the box
- Runs 100% locally

---

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/aminzafar/real-time-object-detector.git
cd real-time-object-detector
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the app**

```bash
python app.py
# Opens a desktop window showing your webcam feed with detections overlaid
# The YOLOv8n model (~6MB) downloads automatically on first run
# Press Q inside the video window to quit
```

---

## Troubleshooting

If the window opens but shows a black screen, your webcam index may be wrong.
Open `app.py` and change `VideoCapture(0)` to `VideoCapture(1)` and try again.

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| [YOLOv8 (Ultralytics)](https://github.com/ultralytics/ultralytics) | Real-time object detection model |
| [OpenCV](https://opencv.org/) | Webcam capture and frame rendering |
| Python 3.11 | Core language |

---

Built by [Amin Zafar](https://github.com/aminzafar)