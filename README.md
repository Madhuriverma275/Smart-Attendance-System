# 🚀 Smart Attendance System Using Face Recognition

## 📌 Project Overview

The Smart Attendance System is an AI-powered attendance management solution that automatically detects and recognizes students' faces using Computer Vision and Face Recognition technology. The system eliminates manual attendance marking, reduces human errors, prevents proxy attendance, and maintains digital attendance records.

Attendance is automatically recorded when a registered student's face is detected through a webcam. The attendance data is stored in both CSV format and SQLite database and can be visualized through an interactive Streamlit dashboard.

---

# 🎯 Problem Statement

Traditional attendance systems are inefficient, time-consuming, and prone to errors. Teachers and administrators spend valuable time manually recording attendance, while proxy attendance remains a common issue.

This project aims to automate the attendance process using facial recognition technology to provide a fast, secure, and reliable attendance management solution.

---

# 🎯 Objectives

* Automate attendance marking process.
* Reduce manual effort and paperwork.
* Prevent proxy attendance.
* Maintain digital attendance records.
* Provide attendance analytics through a dashboard.
* Improve accuracy and efficiency.

---

# 🏗️ System Architecture

```text
Student Registration
        ↓
Face Image Dataset
        ↓
Face Encoding
        ↓
Real-Time Face Detection
        ↓
Face Recognition
        ↓
Attendance Verification
        ↓
CSV + SQLite Storage
        ↓
Dashboard Analytics
```

---

# ✨ Features

### ✅ Student Face Registration

* Capture student images using webcam.
* Store images in dataset folder.

### ✅ Real-Time Face Recognition

* Detect and recognize faces from live camera feed.

### ✅ Automatic Attendance Marking

* Attendance is marked automatically upon successful recognition.

### ✅ Duplicate Attendance Prevention

* Prevents multiple attendance entries for the same student on the same day.

### ✅ CSV Storage

* Stores attendance records in CSV format.

### ✅ SQLite Database Integration

* Stores attendance records in a structured database.

### ✅ Attendance Dashboard

* Interactive Streamlit dashboard.
* Attendance visualization and analytics.

### ✅ Real-Time Monitoring

* Live face detection and recognition.

---

# 🛠️ Technologies Used

## Programming Language

* Python

## Libraries

* OpenCV
* Face Recognition
* NumPy
* Pandas
* Streamlit

## Database

* SQLite

## Concepts

* Computer Vision
* Face Detection
* Face Recognition
* Image Processing
* Database Management

---

# 📂 Project Structure

```text
Smart-Attendance-System/
│
├── dataset/
│   └── Student Images
│
├── attendance/
│   └── attendance.csv
│
├── attendance.db
│
├── register.py
├── attendance.py
├── database.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/Smart-Attendance-System.git

cd Smart-Attendance-System
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# ▶️ How To Run

## Step 1: Create Database

```bash
python database.py
```

---

## Step 2: Register Student

```bash
python register.py
```

Enter student name:

```text
Mahi
```

The system captures face images and stores them inside the dataset folder.

---

## Step 3: Start Attendance System

```bash
python attendance.py
```

The webcam will open and automatically recognize registered students.

Attendance will be stored in:

```text
attendance/attendance.csv
```

and

```text
attendance.db
```

---

## Step 4: Launch Dashboard

```bash
 python -m streamlit run app.py
```

Open browser and view attendance analytics.

---

# 📊 Attendance Record Example

```csv
Name,Date,Time
Mahi,2026-06-23,10:15:20
```

---

# 🗄️ Database Schema

## Attendance Table

| Column | Type    |
| ------ | ------- |
| id     | INTEGER |
| name   | TEXT    |
| date   | TEXT    |
| time   | TEXT    |

---

# 🌍 Real-World Applications

### Educational Institutions

* Schools
* Colleges
* Universities
* Coaching Centers

### Corporate Sector

* Employee Attendance Management
* Workforce Monitoring

### Healthcare

* Staff Attendance Tracking

### Events & Conferences

* Participant Check-In System

### Government Organizations

* Workforce Attendance Monitoring

---

# 🚀 Future Enhancements

* Face Anti-Spoofing Detection
* Masked Face Recognition
* Cloud Database Integration
* Email Attendance Reports
* Excel Export Functionality
* Admin Authentication
* Multi-Camera Support
* Mobile Application
* FaceNet Integration
* ArcFace Integration
* Attendance Percentage Analytics
* AI-Based Attendance Insights

---

# 📈 Expected Outcomes

* Reduce attendance marking time by over 90%.
* Improve attendance accuracy.
* Eliminate manual attendance records.
* Prevent proxy attendance.
* Provide real-time attendance monitoring.

---

# 🎓 Resume Description

Developed an AI-powered Smart Attendance System using Python, OpenCV, Face Recognition, SQLite, and Streamlit. Implemented real-time face detection and recognition, automated attendance recording, duplicate attendance prevention, database integration, and attendance analytics dashboard. The system improves attendance accuracy, reduces manual effort, and provides digital attendance management.

---

# 👩‍💻 Author

Madhuri Verma

B.Tech  (Information Technology)

AI/ML & Software Development Enthusiast

---

#
