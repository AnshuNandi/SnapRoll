# SnapRoll - Main Application

This is the core web application for SnapRoll, built using Streamlit. It handles facial recognition, attendance tracking, and provides dashboards for both students and teachers.

## Features
*   **Real-time Facial Recognition:** Uses `dlib` and `face_recognition` to identify students.
*   **Role-based Access:** Dedicated portals for Teachers (to manage classes and view reports) and Students (to enroll and check their attendance).
*   **Supabase Integration:** Secure data storage for user profiles, biometrics, and attendance logs.

## Local Setup

1. **Navigate to the app directory:**
   ```bash
   cd app
   ```

2. **Install dependencies:**
   Make sure you have a C++ compiler installed (required for `dlib`), then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Set up your Supabase credentials. Create a `.streamlit/secrets.toml` file (or set environment variables) with your Supabase URL and API Key.

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## Deployment
This app is optimized for deployment on [Streamlit Community Cloud](https://share.streamlit.io/). Point your Streamlit app configuration to `app/app.py`.
