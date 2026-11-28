# Drowsiness-Alert-Automatic-Braking-System

A Python-based driver drowsiness detection system that monitors eye movements using computer vision and sends commands to an Arduino for alerts and braking control.

## Features
- Real-time face and eye detection.
- Eye Aspect Ratio (EAR)-based drowsiness detection.
- Multi-level warning and alarm system.
- Arduino-based braking control integration.

## Components Required
- Arduino Uno
- Webcam / USB Camera
- Laptop or Computer
- USB Cable
- Buzzer
- LED Indicators
- Motor Driver Module
- DC Motor
- Connecting Wires
- Breadboard
- Power Supply

*Note: Confirm the hardware components against your actual circuit before publishing.*

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- PySerial
- Arduino

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
pip install opencv-python mediapipe numpy pyserial
```

Download the `face_landmarker.task` model and place it in the project folder.

## Run

```bash
python camera_test.py
python drowsiness.py
```

**Note:** Configure the camera index and Arduino serial port before running. This is an educational prototype, not a certified vehicle safety system.



