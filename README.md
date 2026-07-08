# ObstaVision — Obstacle Detection PoC (SIH 2025, SIH25121)

A personal proof-of-concept for the obstacle detection module of
**Train Accident Prevention System**, built by Team ObstaVision for
Smart India Hackathon 2025 (Problem Statement SIH25121 — *AI enabled
smart railway safety for accident prevention*, Theme: Transportation
and Logistics, Category: Hardware).

> **Scope note:** This repository contains the software-side
> obstacle-detection proof-of-concept I personally built and tested
> — a laptop demo using a phone camera and a pretrained YOLO model.
> It is **not** the team's full proposed hardware system, which was
> designed around an ESP32-CAM, ultrasonic sensors, an IMU, and an
> IoT dashboard (see [Full Team Proposal](#full-team-proposal)
> below). This PoC was used to validate the detection concept ahead
> of/alongside that hardware build.

## What this PoC does

- Streams live video from an iPhone to a laptop over WiFi using
  DroidCam (phone camera exposed as a local IP video stream)
- Reads that stream in Python using OpenCV
- Runs each frame through a **pretrained YOLOv8 model** (Ultralytics,
  trained on the COCO dataset — not fine-tuned on custom railway
  data) to detect objects in real time
- Flags a defined set of object classes (person, vehicle, animal,
  etc.) as "obstacles" and displays a real-time on-screen alert
- Prints an alert to the console when an obstacle is detected —
  in the full team system, this is where a signal would be sent to
  the IoT dashboard / buzzer alert system

## Tech used

- **Python 3**
- **OpenCV** — video capture and frame processing
- **Ultralytics YOLOv8 (pretrained, nano)** — real-time object
  detection
- **DroidCam** — turns a phone into a WiFi IP camera for the laptop
  to read

## Honest limitations

- Uses a **pretrained model**, not fine-tuned on actual railway
  track / obstacle imagery — detections are based on general COCO
  object classes as a stand-in for track-side obstacles
- Runs on a laptop for demo purposes — not the embedded/edge
  hardware (ESP32-CAM) described in the team's full proposal
- No integration with the IoT dashboard, alert system, or braking
  system in this repo — those were part of the broader team pitch,
  not this individual module

## How to run

```bash
pip install -r requirements.txt
```

Edit `DROIDCAM_URL` in `obstacle_detection.py` with your phone's IP
(shown in the DroidCam app once connected to the same WiFi network
as your laptop), then run:

```bash
python obstacle_detection.py
```

Press `q` to quit the live detection window.

## Full team proposal

The complete ObstaVision system, as pitched at SIH 2025, proposed:

- **ESP32-CAM** based real-time track monitoring
- **Ultrasonic sensors (HC-SR04)** for obstacle distance detection
- **MPU6050 IMU** for track vibration/misalignment sensing
- **Relay module, buzzer, LEDs, OLED display** for physical alerts
- **IoT dashboard** for railway authorities (predictive maintenance
  + live incident tracking)
- **LoRa/GSM connectivity** for long-range, low-power deployment
  across remote track sections

This repository covers only the AI/software detection concept I
personally worked on and demoed — it's one module within that larger
proposed system, not the system as a whole.

## What I'd improve with more time

- Fine-tune YOLO on an actual railway obstacle dataset instead of
  relying on general COCO classes
- Move from a laptop/phone demo to running inference directly on the
  ESP32-CAM or a lightweight edge device
- Integrate detection output with the team's proposed IoT alert
  dashboard
