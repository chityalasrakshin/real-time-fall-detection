"""Run the real-time fall-detection demo on a video file or webcam."""

import argparse
import math
from pathlib import Path

import cv2
import cvzone
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent


def parse_source(value: str):
    """Treat numeric sources as webcam indexes and all others as file paths."""
    return int(value) if value.isdigit() else value


def main() -> None:
    parser = argparse.ArgumentParser(description="YOLOv8 fall-detection demo")
    parser.add_argument("--source", default=str(ROOT / "fall.mp4"), help="Video path or webcam index (default: fall.mp4)")
    parser.add_argument("--model", default="yolov8s.pt", help="YOLO model name/path (downloaded automatically if absent)")
    parser.add_argument("--confidence", type=float, default=0.80, help="Minimum person confidence (0-1)")
    args = parser.parse_args()

    cap = cv2.VideoCapture(parse_source(args.source))
    if not cap.isOpened():
        raise SystemExit(f"Cannot open input source: {args.source}")

    # Ultralytics downloads an official weight when a named model is not cached.
    model = YOLO(args.model)
    class_names = (ROOT / "classes.txt").read_text(encoding="utf-8").splitlines()

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.resize(frame, (980, 740))
        for result in model(frame, verbose=False):
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])
                label = class_names[int(box.cls[0])]
                width, height = x2 - x1, y2 - y1
                if label != "person" or confidence < args.confidence:
                    continue

                cvzone.cornerRect(frame, (x1, y1, width, height), l=30, rt=6)
                cvzone.putTextRect(frame, f"person {math.ceil(confidence * 100)}%", (x1 + 8, max(35, y1 - 12)), scale=1.2)
                # A horizontal person box is a simple visual fall heuristic.
                if width > height:
                    cvzone.putTextRect(frame, "Fall Detected", (x1, max(70, y1 - 45)), scale=1.3, colorR=(0, 0, 255))

        cv2.imshow("Real-Time Fall Detection", frame)
        if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
