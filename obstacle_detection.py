"""
=====================================================================
 ObstaVision - Obstacle Detection Proof-of-Concept
 Smart India Hackathon 2025 | SIH25121
 Train Accident Prevention System

 Module: Real-time obstacle detection using a pretrained YOLO model,
 fed by a live phone camera stream over WiFi (via DroidCam / iVCam-
 style virtual camera).

 NOTE ON THIS FILE:
 The original script used during the hackathon was lost afterward.
 This is a faithful reconstruction of the same approach: an iPhone
 camera streamed over WiFi to a virtual camera source, read by
 OpenCV, and passed frame-by-frame through a pretrained YOLO model
 (Ultralytics YOLOv8n, COCO-trained) for real-time object detection.

 This was a personal proof-of-concept built to test and demo the
 detection concept on a laptop, ahead of the team's full proposed
 hardware pipeline (ESP32-CAM + ultrasonic sensors + IMU), which is
 the system described in the official SIH proposal.

 No custom/fine-tuned model was trained for this PoC — it uses
 general pretrained COCO classes (person, car, animal, etc.) as a
 stand-in for track-side obstacles.
=====================================================================
"""

import cv2
from ultralytics import YOLO

# ---------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------
# DroidCam (or similar apps) expose the phone's camera as an IP
# stream on the local WiFi network. Replace with your phone's
# actual IP + port, shown in the DroidCam app when it connects.
DROIDCAM_URL = "http://<phone-ip>:4747/video"

# Pretrained YOLOv8 nano model (fast, lightweight, good for real-time
# demo on a laptop CPU). Trained on the COCO dataset (80 classes).
MODEL_WEIGHTS = "yolov8n.pt"

# Classes we treat as "obstacles" for this demo. COCO doesn't have a
# specific "track obstacle" class, so general classes are used as a
# stand-in, as noted above.
OBSTACLE_CLASSES = {"person", "car", "truck", "cow", "dog", "bicycle", "motorcycle"}

CONFIDENCE_THRESHOLD = 0.5


def run_detection():
    model = YOLO(MODEL_WEIGHTS)

    cap = cv2.VideoCapture(DROIDCAM_URL)
    if not cap.isOpened():
        print(f"Could not open video stream at {DROIDCAM_URL}")
        print("Check that your phone and laptop are on the same WiFi "
              "network and that DroidCam is running.")
        return

    print("Stream connected. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Lost connection to camera stream.")
            break

        results = model(frame, verbose=False)[0]
        obstacle_detected = False

        for box in results.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            conf = float(box.conf[0])

            if conf < CONFIDENCE_THRESHOLD:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            if label in OBSTACLE_CLASSES:
                obstacle_detected = True
                color = (0, 0, 255)  # red box for flagged obstacles
            else:
                color = (0, 255, 0)  # green box for other detected objects

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1 - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        if obstacle_detected:
            cv2.putText(frame, "OBSTACLE DETECTED - ALERT", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
            # In the full team pipeline, this is where an alert would
            # be pushed to the IoT dashboard / buzzer system.
            print("[ALERT] Obstacle detected in frame.")

        cv2.imshow("ObstaVision - Obstacle Detection PoC", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_detection()
