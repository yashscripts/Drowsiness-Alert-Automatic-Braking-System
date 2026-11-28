import cv2

camera = cv2.VideoCapture(1)

if not camera.isOpened():
    print("Camera could not be opened.")
    input("Press Enter to exit...")
    raise SystemExit

print("Camera opened successfully.")
print("Press Q to quit.")

while True:
    success, frame = camera.read()

    if not success:
        print("Could not read camera.")
        break

    cv2.imshow("Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()