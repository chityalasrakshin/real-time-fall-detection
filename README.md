# Real-Time Fall Detection

A Python/OpenCV desktop demo that uses YOLOv8 person detection and a simple bounding-box posture heuristic to flag likely falls in a video stream. It includes a small sample video and can also use a webcam or another local video file.

> This is a demonstration aid, not a medical or emergency-response system. Validate it thoroughly before using it in any safety-critical setting.

## Features

- Runs on the included `fall.mp4`, a local video, or a webcam.
- Uses YOLOv8 to detect people; missing official model weights download automatically on first run.
- Draws person boxes, confidence scores, and a `Fall Detected` warning when a detected person is wider than tall.
- Includes an optional Twilio SMS configuration test that reads credentials from `.env`.

## Tech stack

Python 3.9+, OpenCV, Ultralytics YOLOv8, cvzone, and (optionally) Twilio with python-dotenv.

## Folder structure

```text
.
|- main.py           # Detection application
|- fall.py           # Alternative heuristic prototype
|- sms.py            # Optional Twilio configuration test
|- classes.txt       # COCO class labels
|- fall.mp4          # Sample input video
|- requirements.txt  # Python dependencies
|- .env.example      # Safe environment-variable template
`- .gitignore
```

## Prerequisites

- Python 3.9 or newer (3.10+ recommended)
- `pip`
- A webcam only when using a webcam source
- Internet access on first run to download `yolov8s.pt` automatically

## Installation

```bash
git clone https://github.com/chityalasrakshin/real-time-fall-detection.git
cd real-time-fall-detection
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS/Linux
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Environment variables (optional SMS)

Detection does not need environment variables. To test Twilio SMS access, copy `.env.example` to `.env` and replace each placeholder with your Twilio values. Never commit `.env`.

```bash
python sms.py
```

## Run the application

There is no separate frontend or backend: this repository is a single local Python desktop application.

```bash
# Included sample video
python main.py

# A webcam (first camera)
python main.py --source 0

# Another video and a different YOLO model
python main.py --source path/to/video.mp4 --model yolov8n.pt
```

Press `q` or `Esc` in the video window to quit. `fall.py` remains available as an alternative prototype:

```bash
python fall.py
```

## Build and deployment

No frontend build step or server deployment is required. For distribution, deploy this repository with Python and the requirements above; ensure the target has access to a display/camera as needed. Model weights are intentionally not stored in Git and are downloaded by Ultralytics on first use. For offline deployments, download the required `.pt` model in advance and pass its path with `--model`.

## Troubleshooting

- **`Cannot open input source`**: verify the video path, or try another webcam index such as `--source 1`.
- **No window / OpenCV GUI error**: run on a desktop session with display support; headless environments cannot show the video window.
- **Model download fails**: restore internet access or download a YOLOv8 weight manually and provide its local path with `--model`.
- **`ModuleNotFoundError`**: activate `.venv` and rerun `python -m pip install -r requirements.txt`.
- **Twilio error**: check that every variable in `.env` is set, uses quoted E.164 phone numbers such as `+15551234567`, and that the account permits the destination number.
