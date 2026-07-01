# Smart Gesture-Based Attendance System

## Overview

The **Smart Gesture-Based Attendance System** is an automated attendance solution that combines **computer vision**, **hand gesture recognition**, and an **ESP32-hosted web interface** to provide a seamless and contactless attendance process.

The system uses **MediaPipe** for real-time hand gesture detection. Users connect to the **ESP32's Wi-Fi hotspot**, which hosts a local web dashboard. After logging in with their **email ID** and **roll number**, the system verifies the entered details against the student records stored in an Excel database. Once the user is authenticated and the required gesture is detected, the attendance is automatically recorded.

---

## Features

* Real-time hand gesture detection using **MediaPipe**
* Contactless attendance marking
* ESP32-hosted local web dashboard
* User authentication using **Email ID** and **Roll Number**
* Verification against an Excel-based student database
* Automatic attendance recording after successful authentication
* Lightweight and portable system requiring only an ESP32 and a camera
* Suitable for classrooms, laboratories, and small-scale attendance applications

---

## Technologies Used

* **Python**
* **MediaPipe**
* **OpenCV**
* **ESP32**
* **HTML**
* **CSS**
* **JavaScript**
* **Excel (Student Database)**
* **Flask/Python Backend** *(if applicable)*

---

## System Workflow

1. ESP32 creates a Wi-Fi hotspot.
2. User connects to the ESP32 network.
3. The hosted dashboard opens in a web browser.
4. User enters their Email ID and Roll Number.
5. The system verifies the credentials using the stored Excel database.
6. The webcam captures live video.
7. MediaPipe detects the predefined hand gesture.
8. If both authentication and gesture verification are successful, attendance is marked automatically.
9. Attendance records are updated for future reference.

---

## Project Structure

```
Attendance-System/
│
├── web_interface.py
├── attendance_system/
 └── attendance_system.ino
├── templates/
├── static/
├── attendance.xlsx
├── _pycache_
└── README.md
```

---

## Installation

1. Clone this repository.

```bash
git clone https://github.com/your-username/attendance-system.git
```

2. Install the required Python packages.

```bash
pip install -r requirements.txt
```

3. Connect the ESP32 and upload the required firmware.

4. Place the student database (`students.xlsx`) inside the `database` folder.

5. Run the application.

```bash
python app.py
```

6. Connect your device to the ESP32 Wi-Fi network.

7. Open the hosted dashboard in your browser and log in using your Email ID and Roll Number.

---

## Future Improvements

* Face recognition-based authentication
* QR code integration
* Cloud database support
* Real-time attendance analytics
* Multi-classroom management
* Secure encrypted user authentication
* Mobile application support

---

## Applications

* Educational Institutions
* Laboratories
* Workshops
* Training Centers
* Small Organizations
* Contactless Attendance Systems

---

## Authors

Developed as an academic project demonstrating the integration of **MediaPipe**, **ESP32**, and **Computer Vision** for an intelligent attendance management system.
