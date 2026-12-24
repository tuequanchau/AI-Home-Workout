# Smurf Fitness — AI Home Workout Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Award-1st%20Place%20(Data%20Science%20Track%20%7C%20HCMUT%20Engineering%20Day)-gold?style=for-the-badge" alt="1st Place Data Science Track">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Web%20App-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/MediaPipe-Pose%2033%20Landmarks-4285F4?style=for-the-badge" alt="MediaPipe">
  <img src="https://img.shields.io/badge/Tests-64%20Passed-22C55E?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests 64 Passed">
</p>

> 🇻🇳 **Vietnamese version:** [README.vi.md](README.vi.md)

**Smurf Fitness** is a real-time, computer-vision-powered home workout assistant that runs locally in the browser using only a standard **webcam**. Built with **OpenCV**, **MediaPipe Pose Landmarker (33 body landmarks)**, and **FastAPI**, the application overlays a live skeleton feed, automatically counts repetitions across **10 exercises** using geometric **Finite State Machines (FSM)**, and delivers real-time posture feedback in Vietnamese.

> **Privacy-first design:** Everything runs locally on `localhost` (`127.0.0.1`). Webcam frames are processed in memory and are **never recorded or uploaded** to any external server.

---

## Key Features

- **Real-time Pose Estimation & Skeleton Overlay:** Detects 33 full-body landmarks via MediaPipe Pose Landmarker (Tasks Video API with Legacy fallback) and streams annotated MJPEG frames over FastAPI.
- **10 Supported Exercises with FSM Rep Counting:** Tracks joint angles, body alignment, and normalized landmark ratios with visibility filtering (`visibility >= 0.5`) to reduce noisy counts.
- **Live Posture Feedback:** Provides stage-by-stage coaching cues and form-correction warnings (e.g., shallow squat depth, sagging hips during plank/push-up).
- **Interactive Web Interface:** Includes an exercise catalog with interactive muscle-group previews, motion demonstration GIFs, session controls (*Start / Pause / Resume / Finish*), workout summary, BMI calculator, and local attendance streak tracking.
- **Smart Camera Lifecycle:** Background model warm-up and automatic webcam shutdown after 15 seconds of inactivity (`IDLE_TIMEOUT`) to conserve resources.
- **Automated Test Suite:** 64 unit tests (`pytest`) covering angle geometry, landmark parsing, feedback logic, all 10 exercise counters, camera/pose wrappers, and session management.

---

## Visual Preview

| Squat Demo | Push-Up Demo | Jumping Jack Demo | Plank Demo |
| :---: | :---: | :---: | :---: |
| <img src="interface/gifmophong/Squats.gif" width="180" alt="Squat"> | <img src="interface/gifmophong/Push_up.gif" width="180" alt="Push-Up"> | <img src="interface/gifmophong/Jumpingjacks.gif" width="180" alt="Jumping Jack"> | <img src="interface/gifmophong/Plank.gif" width="180" alt="Plank"> |

*(Tip: You can replace or add a live screenshot of the running web UI with skeleton overlay here.)*

---

## System Architecture

```text
Webcam (OpenCV)
   │
   ▼
PoseDetector (camera/pose_detection.py) ──► 33 MediaPipe Landmarks + Skeleton Overlay
   │
   ▼
Exercise Analyzer (analysis/*.py)       ──► 2D Joint Angles / Ratios + Finite State Machine
   │                                        ──► Reps, State, Real-time Feedback (feedback.py)
   ▼
WorkoutManager (core/workout_manager.py)──► Thread-safe State + MJPEG Frame Buffer
   │
   ▼
FastAPI Server (main.py)                ──► REST API (/api/*) & Web UI (interface/interface/*)
```

---

## Supported Exercises

| # | Exercise | Exercise Key | Core Biomechanical Metric |
| :-: | :--- | :--- | :--- |
| 1 | Squat | `squat` | Knee angle (Hip–Knee–Ankle) across 4 states |
| 2 | Jumping Jack | `jumping_jack` | Wrist-above-shoulder check + Ankle/Hip width ratio |
| 3 | High Knees | `high_knees` | Alternating Knee-above-Hip vertical lift threshold |
| 4 | Push-Up | `push_up` | Elbow flexion angle + Shoulder–Hip–Ankle alignment |
| 5 | Plank | `plank` | Continuous Shoulder–Hip–Ankle alignment + hold timer |
| 6 | Standing Side Leg Raises | `standing_side_leg_raises` | Lateral Ankle-to-Hip displacement / Hip width ratio |
| 7 | Single-Leg Romanian Deadlift | `single_leg_romanian_deadlift` | Hip-hinge body alignment angle |
| 8 | Skater Squat | `skater_squat` | Knee flexion angle (`STANDING` ↔ `LOWERED`) |
| 9 | Leg Raise | `leg_raise` | Torso-to-thigh angle (Shoulder–Hip–Knee) |
| 10 | Reverse Lunge | `reverse_lunge` | Knee flexion angle (`STANDING` ↔ `LOWERED`) |

---

## Project Structure

```text
AI-Home-Workout/
├── main.py                     # Main FastAPI entrypoint (Web UI + AI Backend + API)
├── requirements.txt            # Python dependencies
├── analysis/                   # Biomechanical angle helpers, feedback & 10 exercise counters
│   ├── angle_calculation.py
│   ├── exercise_utils.py
│   ├── landmark_utils.py
│   ├── feedback.py
│   └── <exercise>.py           # 10 individual exercise FSM modules
├── camera/                     # OpenCV capture & MediaPipe Pose Landmarker wrapper
│   ├── camera.py
│   ├── pose_detection.py
│   └── pose_landmarker_lite.task
├── core/
│   └── workout_manager.py      # Threaded camera/session orchestration & MJPEG streaming
├── interface/
│   ├── ui_preview.py           # Standalone HTML UI preview server (no webcam required)
│   ├── gifmophong/             # 10 exercise demo GIFs & 10 muscle-group diagrams
│   └── interface/              # Home, Workout, and Summary HTML page generators
└── tests/                      # 64 automated unit tests (pytest)
    ├── conftest.py
    ├── test_angles.py
    ├── test_camera.py
    ├── test_exercises.py
    ├── test_feedback.py
    ├── test_landmark.py
    ├── test_pose_detection.py
    └── test_workout.py
```

---

## Quick Start

### Prerequisites
- **Python 3.10+** (tested on **Python 3.13** on Windows 10/11).
- Working webcam (not currently occupied by Zoom, Teams, Meet, etc.).
- Modern browser (Chrome or Edge) with Internet access (for Tailwind CSS / fonts via CDN).

### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone https://github.com/tuequanchau/AI-Home-Workout.git
   cd AI-Home-Workout
   ```

2. **Create a virtual environment and install dependencies:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     python -m pip install -r requirements.txt
     ```
     *(If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope Process Bypass` first.)*
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     ```

3. **Start the application (from the project root):**
   ```powershell
   python -m uvicorn main:app --port 8000
   ```
   *(Alternatively, run `python main.py`.)*

4. **Open in browser:** Visit **http://127.0.0.1:8000** (press `Ctrl+C` in the terminal to stop).
   - *UI-only preview mode (no webcam required):* `python -m uvicorn interface.ui_preview:app --port 8001`

### Best Practices for Accurate Tracking
- Place the camera at **chest or hip height**, approximately **2 meters** away so your **full body** is visible.
- Ensure good lighting, a clear background, and avoid overly loose clothing.

---

## Running Tests

Run the full unit test suite (no webcam required):
```bash
python -m pytest -v
```
Expected result: **`64 passed`**.

---

## API Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Camera status, active analyzer engine per exercise, and import diagnostics |
| `GET` | `/api/exercises` | List of all 10 supported exercises |
| `GET` | `/api/video_feed` | Real-time MJPEG stream with MediaPipe skeleton overlay |
| `GET` | `/api/state` | Live session state (`reps`, `state`, `feedback`, `warning`, `fps`) |
| `POST` | `/api/session/start` | Start a workout session (`{"exercise": "squat"}`) |
| `POST` | `/api/session/pause` / `resume` / `stop` | Control session lifecycle and finalize workout summary |

---

## Troubleshooting

- **Port 8000 already in use:** Run with `--port 8001` and open `http://127.0.0.1:8001`.
- **Camera indicator on but black screen:** Open `http://127.0.0.1:8000/api/health` to inspect `camera_error`, then try setting environment variables `CAMERA_BACKEND=default`, `CAMERA_MJPG=0`, or `CAMERA_ID=1`. Ensure Windows Camera privacy permissions allow desktop apps.
- **Reps not counting:** Step back until all required joints are visible and check lighting.

---

## Current Limitations & Future Work

- Designed for **single-user, single-camera** local use.
- 2D joint angle accuracy depends on camera viewing angle (side view vs. front view depending on the exercise); future versions can leverage **3D world landmarks** and adaptive user calibration.
- Workout history is currently stored locally in browser `sessionStorage` / `localStorage` rather than a persistent database.
- Future roadmap: voice feedback (Text-to-Speech), workout analytics dashboard, and ML-based form classification.

---

## Team & Academic Context

- **Course / Class:** *Introduction to Engineering (Nhập môn Kỹ thuật)* — **Group K5DL2**
- **Program:** Data Science, **Ho Chi Minh City University of Technology (HCMUT – VNU-HCM)**
- **Recognition:** Awarded **1st Place (Highest Score)** among Data Science freshman teams at **HCMUT Engineering Day**.
