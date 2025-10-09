# Face Recognition Attendance System

A **Face Recognition Attendance System** that automatically records attendance by detecting and recognizing faces in real-time. Built using **Flask**, **OpenCV**, and **DeepFace**.

---

## Features

- Real-time face recognition for attendance  
- Web-based interface using Flask  
- Stores attendance records in CSV files  
- Easy to add new students to the system  

## Setup & Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/supender03/Face-Recognition-Attendance-System.git
cd Face-Recognition-Attendance-System
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```
### Step 3: Run the Application
```bash
python app.py
```
### Step 4: Open in Browser
Open your web browser and go to:
```
http://127.0.0.1:5000/
```
### How It Works

User Interface: Access the web app and start the camera.

Face Detection: OpenCV captures frames from the webcam and detects faces.

Face Recognition: DeepFace compares detected faces with the stored student images.

Attendance Marking: Recognized students are logged in attendance.csv with date and time.

### Dependencies

Flask

OpenCV (opencv-python)

DeepFace

Pandas

Numpy

All dependencies are listed in requirements.txt.

### License

This project is licensed under the MIT License.
