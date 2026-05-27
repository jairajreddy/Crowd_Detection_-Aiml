# AI Crowd Analytics System

## 📌 Project Overview

This project is an AI-based Crowd Detection and Analytics System developed using YOLOv8, Flask, OpenCV, and Python.

The system can:

* Detect people in real time using a webcam
* Count the number of people
* Analyze uploaded CCTV or normal videos
* Generate crowd heatmaps
* Generate timeline-based crowd statistics
* Create downloadable crowd analysis reports

The project is designed for smart surveillance and crowd monitoring applications.

---

# 🚀 Features

## ✅ Live Webcam Detection

* Real-time person detection
* Live crowd counting
* Bounding boxes around detected people

## ✅ Video Upload Analysis

* Upload CCTV footage or normal videos
* Automatic crowd analysis

## ✅ Timeline Crowd Analytics

* Crowd count at different timestamps
* Peak crowd detection

## ✅ Crowd Heatmap

* Shows high crowd density areas
* Red regions indicate high crowd concentration

## ✅ Report Generation

* Generates downloadable crowd analysis reports

## ✅ Modern Dashboard UI

* Professional frontend interface
* Real-time analytics display

---

# 🛠 Technologies Used

* Python
* YOLOv8
* Flask
* OpenCV
* HTML
* CSS
* JavaScript
* NumPy

---

# 📁 Project Structure

```text id="readmestructure"
pythonProject/
│
├── app.py
├── yolo_stream.py
├── video_processor.py
├── analytics.py
├── heatmap_generator.py
├── report_generator.py
├── yolov8n.pt
│
├── templates/
│   ├── index.html
│   ├── upload.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   ├── uploads/
│   ├── heatmaps/
│   └── reports/
│
└── .venv/
```

---

# ⚙️ How the System Works

## Step 1 — Input

The system accepts:

* Live webcam feed
* Uploaded video files

---

## Step 2 — YOLO Detection

YOLOv8 detects people in each video frame.

The model:

* Identifies persons
* Draws bounding boxes
* Counts detected people

---

## Step 3 — Crowd Analysis

The system analyzes:

* Number of people
* Peak crowd count
* Crowd count over time

---

## Step 4 — Heatmap Generation

The system tracks where people appear most frequently and generates a crowd heatmap.

---

## Step 5 — Report Generation

A report is generated containing:

* Average crowd count
* Peak crowd count
* Peak time
* Timeline analysis

---

# ▶️ Installation Steps

## 1️⃣ Clone the Repository

```bash id="clone"
git clone <your-github-repo-link>
```

---

## 2️⃣ Open Project Folder

```bash id="cd"
cd pythonProject
```

---

## 3️⃣ Create Virtual Environment

```bash id="venv"
python -m venv .venv
```

---

## 4️⃣ Activate Virtual Environment

### Windows

```bash id="activate"
.venv\Scripts\activate
```

---

## 5️⃣ Install Required Libraries

```bash id="install"
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash id="run"
python app.py
```

Open browser:

```text id="browser"
http://127.0.0.1:5000/
```

---

# 📊 Dashboard Features

The dashboard displays:

* Live webcam feed
* Current crowd count
* Video analytics
* Crowd heatmap
* Timeline statistics
* Downloadable reports

---

# 🌍 Applications

* Smart surveillance
* Shopping mall monitoring
* Airport crowd management
* Railway station analytics
* Stadium crowd monitoring
* Smart city systems

---

# 📌 Future Enhancements

* Multi-camera support
* PDF report generation
* Alert system
* Cloud deployment
* Mobile application support

---

# 👨‍💻 Developed By

Jairaj Reddy

---

# 📄 License

This project is developed for educational and research purposes.
