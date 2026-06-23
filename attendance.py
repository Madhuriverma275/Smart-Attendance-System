import face_recognition
import cv2
import os
import pandas as pd
import sqlite3

from datetime import datetime

known_encodings = []
known_names = []

# Load Dataset
for person in os.listdir("dataset"):

    person_folder = os.path.join("dataset", person)

    if not os.path.isdir(person_folder):
        continue

    image_path = os.path.join(person_folder, "0.jpg")

    try:
        image = face_recognition.load_image_file(image_path)

        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:
            known_encodings.append(encodings[0])
            known_names.append(person)

    except:
        pass


def mark_attendance(name):

    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    # Read CSV
    df = pd.read_csv("attendance/attendance.csv")

    already_marked = (
        (df["Name"] == name) &
        (df["Date"] == today)
    ).any()

    if already_marked:
        return

    new_row = pd.DataFrame({
        "Name": [name],
        "Date": [today],
        "Time": [current_time]
    })

    new_row.to_csv(
        "attendance/attendance.csv",
        mode="a",
        header=False,
        index=False
    )

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO attendance(name,date,time)
        VALUES(?,?,?)
        """,
        (name, today, current_time)
    )

    conn.commit()
    conn.close()

    print(f"{name} Attendance Marked")


cam = cv2.VideoCapture(0)

while True:

    ret, frame = cam.read()

    if not ret:
        continue

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb)

    face_encodings = face_recognition.face_encodings(
        rgb,
        face_locations
    )

    for face_encoding, face_location in zip(
        face_encodings,
        face_locations
    ):

        matches = face_recognition.compare_faces(
            known_encodings,
            face_encoding
        )

        name = "Unknown"

        if True in matches:

            index = matches.index(True)

            name = known_names[index]

            mark_attendance(name)

        top, right, bottom, left = face_location

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()