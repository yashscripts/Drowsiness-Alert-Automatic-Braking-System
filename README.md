# Drowsiness-Alert-Automatic-Braking-System
Drowsiness Alert & Automatic Braking System

A real-time driver drowsiness detection system using computer vision and facial landmark analysis. The system monitors the driver's eye movements and detects prolonged eye closure to identify signs of fatigue. It communicates with an Arduino through serial communication to trigger warning, alarm, slowing, and stopping commands.

Features

Real-Time Face Detection: Uses MediaPipe Face Landmarker to detect facial landmarks.

Eye Aspect Ratio (EAR): Monitors eye closure using the Eye Aspect Ratio technique.

Drowsiness Detection: Identifies prolonged eye closure.

Multi-Level Alert System: Sends different commands based on how long the eyes remain closed.

Arduino Communication: Communicates with an Arduino over serial communication.

Camera Testing: Includes a separate script to test camera functionality.

How It Works

The camera continuously captures the driver's face.

MediaPipe detects facial landmarks.

The system calculates the Eye Aspect Ratio (EAR).

If the EAR falls below the configured threshold, the eye-closure timer starts.

Based on the duration of eye closure, the system sends commands to the Arduino.

Alert Levels

Eye Closure Duration

Command

Action

Less than 2 seconds

N

Normal

2–3 seconds

W

Warning

3–4 seconds

A

Alarm

4–5 seconds

S

Slow down

5 seconds or more

X

Stop

If no face is detected or the driver's eyes reopen, the system resets the timer and sends the corresponding reset/normal command.

Technologies Used

Python

OpenCV

MediaPipe

NumPy

PySerial

Arduino (for hardware communication)

Project Structure

Drowsiness-Alert-Automatic-Braking-System/
│
├── camera_test.py
├── drowsiness.py
├── face_landmarker.task
├── requirements.txt
├── arduino/
│   └── arduino_code.ino
└── README.md

Note: The MediaPipe model file and Arduino sketch are required for the complete setup but were not included in the uploaded Python files.

Installation & Setup

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/drowsiness-alert-automatic-braking-system.git
cd drowsiness-alert-automatic-braking-system

2. Install Dependencies

pip install -r requirements.txt

3. Download the MediaPipe Model

Download the face_landmarker.task model and place it in the project root directory.

4. Configure Arduino

Connect the Arduino to your computer.

Upload the corresponding Arduino sketch.

Update the serial port in drowsiness.py according to your system.

SERIAL_PORT = "COM16"
BAUD_RATE = 9600

5. Run the Camera Test

python camera_test.py

6. Run the Drowsiness Detection System

python drowsiness.py

Requirements

Create a requirements.txt file with:

opencv-python
mediapipe
numpy
pyserial

Hardware Requirements

Webcam or USB camera

Arduino board

Compatible warning/alarm and braking-control hardware

USB cable and required connections

The exact hardware and braking mechanism depend on the Arduino circuit and sketch.

Future Improvements

Improve detection accuracy under different lighting conditions.

Add head-pose and yawning detection.

Develop a more robust alert mechanism.

Integrate GPS and emergency notification features.

Test and improve the system in controlled environments.

Safety Disclaimer

This project is an educational prototype. It is not a certified automotive safety system. Do not connect it to a real vehicle's braking system or rely on it for driving safety without professional engineering, extensive testing, and appropriate safety certification.
