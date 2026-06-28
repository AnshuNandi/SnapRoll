<div align="center">
  <img src="https://i.ibb.co/YTYGn5qV/logo.png" alt="SnapRoll Logo" width="100">
  
  # SnapRoll: AI-Powered Biometric Attendance System

  **Revolutionizing the classroom with next-gen computer vision and voice biometrics.**

  [![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/) [![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io/) [![Flask](https://img.shields.io/badge/Flask-000000.svg?logo=flask&logoColor=white)](https://flask.palletsprojects.com/) [![Supabase](https://img.shields.io/badge/Supabase-3ECF8E.svg?logo=supabase&logoColor=white)](https://supabase.com/)
</div>

---

## 📖 Overview

**SnapRoll** is an automated, high-accuracy attendance management system designed to eliminate the friction of manual roll calls. By leveraging state-of-the-art facial recognition (`dlib`, `face_recognition`), audio analysis, and a highly scalable backend, SnapRoll allows teachers to securely take attendance in seconds.

Whether taking attendance via a single snapshot of a classroom or handling individual student enrollments, SnapRoll drastically reduces administrative overhead and digitizes classroom data for real-time analytics.

## ✨ Key Features

* **Real-Time Facial Recognition**: Utilizes deep learning-based facial feature extraction to identify multiple students instantly from a single image or webcam feed.
* **Dual-Role Architecture**:
  * **🧑‍🏫 Teacher Portal**: Create classes, generate unique join codes, upload class photos for bulk attendance, and view rich data visualizations of attendance history.
  * **🎓 Student Portal**: Self-enroll using subject codes, register facial/voice biometrics, and monitor personal attendance records.
* **Secure & Scalable Backend**: Fully integrated with **Supabase** (PostgreSQL) for secure storage of encrypted user profiles, relational attendance logs, and biometric data.
* **Zero-Friction Onboarding**: A dedicated Flask-powered landing page to introduce the product, alongside an intuitive Streamlit UI that requires no technical expertise to operate.

## 🏗️ Architecture & Monorepo Structure

This project follows a monorepo structure, cleanly separating the promotional front-end from the heavy data-processing application.

```text
SnapRoll-AI-Attendance/
├── app/                  # Main Streamlit Web Application
│   ├── src/              # UI Components, Screens, and API Logic
│   ├── app.py            # Streamlit Entry Point
│   └── requirements.txt  # Python Dependencies (dlib, Streamlit)
│
├── landing/              # Promotional Landing Page
│   ├── static/           # CSS, Images, Assets
│   ├── templates/        # Jinja2 HTML Templates
│   ├── app.py            # Flask Entry Point
│   └── vercel.json       # Serverless Deployment Config
│
└── README.md             # Project Documentation (You are here!)
```

## 🛠️ Tech Stack

* **Frontend (App):** [Streamlit](https://streamlit.io/) (for rapid, data-centric UI development)
* **Frontend (Landing):** HTML5, CSS3, [Flask](https://flask.palletsprojects.com/) (Jinja2)
* **Backend & Auth:** [Supabase](https://supabase.com/) (PostgreSQL, Row Level Security)
* **Computer Vision & ML:** `dlib`, `face_recognition`, `scikit-learn`, `librosa`
* **Deployment:** Vercel (Landing Page), Streamlit Community Cloud (App)

---

## 🚀 Getting Started

To run this project locally, you will need to set up both the landing page and the main web app.

### Prerequisites

* Python 3.10+
* A C++ Compiler (e.g., CMake, Visual Studio Build Tools) required to build `dlib`.
* A [Supabase](https://supabase.com/) Account (Free Tier is sufficient).

### 1. Database Setup (Supabase)

1. Create a new project in Supabase.
2. Go to Project Settings -> API and copy your **Project URL** and **anon/public Key**.
3. Create the required tables (Users, Subjects, Enrollments, Attendance Logs) in the SQL editor (schema provided in the source code).

### 2. Running the Main App (Streamlit)

```bash
# Navigate to the app directory
cd app

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create a .streamlit/secrets.toml file and add:
# SUPABASE_URL = "your-url"
# SUPABASE_KEY = "your-key"

# Launch the app
streamlit run app.py
```

### 3. Running the Landing Page (Flask)

```bash
# Navigate to the landing directory
cd landing

# Install dependencies (only flask required)
pip install flask

# Launch the landing page
python app.py
# View at http://127.0.0.1:5002
```

## 🌍 Deployment

* **Landing Page**: Optimized for [Vercel](https://vercel.com). Simply import the `landing` directory into Vercel and it will automatically deploy using the provided `vercel.json`.
* **Main App**: Optimized for [Streamlit Community Cloud](https://share.streamlit.io/). Point your configuration to `app/app.py`. Note that the initial build may take 5-10 minutes as it compiles `dlib` C++ binaries.

<div align="center">
  <b>Created with ❤️ by <a href="https://github.com/Anshu-Nandi">Anshu Nandi</a></b>
</div>

