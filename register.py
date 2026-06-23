import cv2
import os

name = input("Enter Student Name: ")

path = os.path.join("dataset", name)

os.makedirs(path, exist_ok=True)

cam = cv2.VideoCapture(0)

count = 0

while count < 20:

    ret, frame = cam.read()

    if not ret:
        continue

    cv2.imshow("Capture Images", frame)

    cv2.imwrite(
        os.path.join(path, f"{count}.jpg"),
        frame
    )

    count += 1

    if cv2.waitKey(200) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()

print("Images Saved Successfully")