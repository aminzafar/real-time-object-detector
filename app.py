import cv2
import time
from ultralytics import YOLO

model = YOLO('yolov8m.pt')
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Error: Could not open webcam. Try changing the index in cv2.VideoCapture(0).")
    exit()

print("Detector running, press 'q' to quit.")

prev_time = time.time()
annotated = None
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    
    frame_count += 1

    if frame_count % 2 == 0:
        results = model(frame, verbose=False, imgsz=320)
        annotated = results[0].plot()

        curr_time = time.time()
        fps = 1 / (curr_time - prev_time)
        prev_time = curr_time

        cv2.putText(annotated, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        object_count = len(results[0].boxes)
        cv2.putText(annotated, f"Objects: {object_count}", (10, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    if annotated is not None:
        cv2.imshow("YOLOv8 Real-time Object Detector", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()