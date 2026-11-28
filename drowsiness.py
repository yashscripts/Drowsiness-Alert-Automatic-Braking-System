import cv2
import mediapipe as mp
import numpy as np
import serial
import time
import os

# ============================================================
# SETTINGS
# ============================================================

SERIAL_PORT = "COM16"       # CHANGE THIS if your Arduino uses another COM port
BAUD_RATE = 9600

MODEL_PATH = "face_landmarker.task"

# Eye closure threshold
EAR_THRESHOLD = 0.20

# Timing
WARNING_TIME = 2.0
ALARM_TIME = 3.0
SLOW_TIME = 4.0
STOP_TIME = 5.0

# ============================================================
# CHECK MODEL FILE
# ============================================================

if not os.path.exists(MODEL_PATH):
    print("ERROR: face_landmarker.task was not found.")
    print("Make sure it is inside the Driver_Drowsiness_Project folder.")
    input("Press Enter to exit...")
    raise SystemExit

# ============================================================
# CONNECT TO ARDUINO
# ============================================================

try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print("Arduino connected successfully!")
except Exception as e:
    print("Could not connect to Arduino.")
    print("Check your COM port.")
    print(e)
    input("Press Enter to exit...")
    raise SystemExit

# ============================================================
# MEDIAPIPE FACE LANDMARKER
# ============================================================

BaseOptions = mp.tasks.BaseOptions
VisionRunningMode = mp.tasks.vision.RunningMode
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.IMAGE,
    num_faces=1
)

landmarker = FaceLandmarker.create_from_options(options)

# ============================================================
# EYE LANDMARKS
# ============================================================

# Same eye landmark positions used by the previous program
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]

# ============================================================
# FUNCTIONS
# ============================================================

def distance(p1, p2):
    return np.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )


def eye_aspect_ratio(landmarks, eye_points):
    points = []

    for index in eye_points:
        points.append([
            landmarks[index].x,
            landmarks[index].y
        ])

    vertical_1 = distance(points[1], points[5])
    vertical_2 = distance(points[2], points[4])
    horizontal = distance(points[0], points[3])

    if horizontal == 0:
        return 0

    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)

    return ear


def send_command(command):
    try:
        arduino.write(command.encode())
    except:
        pass


# ============================================================
# CAMERA
# ============================================================

camera = cv2.VideoCapture(1)

if not camera.isOpened():
    print("ERROR: Could not open webcam.")
    arduino.close()
    input("Press Enter to exit...")
    raise SystemExit

print("Camera started.")
print("Press Q to quit.")

eyes_closed_start = None
last_command = ""

# ============================================================
# MAIN LOOP
# ============================================================

try:

    while True:

        success, frame = camera.read()

        if not success:
            print("Could not read camera frame.")
            break

        # Mirror camera view
        frame = cv2.flip(frame, 1)

        # Convert BGR → RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Create MediaPipe image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Detect face landmarks
        result = landmarker.detect(mp_image)

        face_found = False
        eyes_closed = False
        ear = 0.0

        # ====================================================
        # FACE DETECTED
        # ====================================================

        if result.face_landmarks:

            face_found = True

            landmarks = result.face_landmarks[0]

            left_ear = eye_aspect_ratio(
                landmarks,
                LEFT_EYE
            )

            right_ear = eye_aspect_ratio(
                landmarks,
                RIGHT_EYE
            )

            ear = (left_ear + right_ear) / 2.0

            # Determine eye state
            if ear < EAR_THRESHOLD:
                eyes_closed = True

        # ====================================================
        # NO FACE
        # ====================================================

        if not face_found:

            eyes_closed_start = None

            status = "NO FACE"

            send_command("X")

            cv2.putText(
                frame,
                status,
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        # ====================================================
        # EYES OPEN
        # ====================================================

        elif not eyes_closed:

            eyes_closed_start = None

            status = "EYES OPEN"

            send_command("N")

        # ====================================================
        # EYES CLOSED
        # ====================================================

        else:

            if eyes_closed_start is None:
                eyes_closed_start = time.time()

            closed_time = time.time() - eyes_closed_start

            # -----------------------------------------------
            # Less than 2 seconds
            # -----------------------------------------------

            if closed_time < WARNING_TIME:

                status = "EYES CLOSED"

                send_command("N")

            # -----------------------------------------------
            # 2 - 3 seconds
            # -----------------------------------------------

            elif closed_time < ALARM_TIME:

                status = "WARNING"

                send_command("W")

            # -----------------------------------------------
            # 3 - 4 seconds
            # -----------------------------------------------

            elif closed_time < SLOW_TIME:

                status = "DROWSINESS ALERT"

                send_command("A")

            # -----------------------------------------------
            # 4 - 5 seconds
            # -----------------------------------------------

            elif closed_time < STOP_TIME:

                status = "SLOWING DOWN"

                send_command("S")

            # -----------------------------------------------
            # 5+ seconds
            # -----------------------------------------------

            else:

                status = "STOPPED"

                send_command("X")

            # Display timer
            cv2.putText(
                frame,
                f"Eyes closed: {closed_time:.1f} sec",
                (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

        # ====================================================
        # DISPLAY INFORMATION
        # ====================================================

        cv2.putText(
            frame,
            f"Status: {status}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"EAR: {ear:.3f}",
            (30, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "Press Q to quit",
            (30, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "Driver Drowsiness Detection",
            frame
        )

        # Quit with Q
        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

finally:

    # Stop motor when program exits
    send_command("X")

    time.sleep(0.5)

    camera.release()
    landmarker.close()
    arduino.close()

    cv2.destroyAllWindows()

    print("Program stopped.")