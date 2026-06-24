# Peace Sign Blur

Real-time hand gesture recognition using MediaPipe Tasks and OpenCV.

When a ✌️ peace sign is detected in front of the webcam, the entire video feed is automatically blurred. The blur is removed immediately when the gesture is no longer detected.

## Features

* Real-time webcam processing
* Peace sign (✌️) gesture detection
* Automatic Gaussian blur effect
* Multi-hand support
* FPS counter
* Temporal smoothing to reduce flickering
* MediaPipe Tasks API (modern API)
* Modular and extensible architecture
* Cross-platform support (Windows, Linux, macOS)

---

## Demo

### Normal Mode

Video feed is displayed normally.

### Peace Sign Detected

When a peace sign is detected:

* Peace Sign Detected
* Blur Active

The webcam feed becomes heavily blurred.

---

## Project Structure

```text
peace_sign_blur/
│
├── LICENSE
├── README.md
├── .gitignore
├── requirements.txt
├── main.py
├── gesture_detector.py
├── config.py
├── download_model.py
│
├── models/
│   └── hand_landmarker.task
│
└── utils/
    ├── fps.py
    └── smoothing.py
```

---

## Requirements

* Python 3.13+
* Webcam
* OpenCV
* MediaPipe

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/peace-sign-blur.git

cd peace-sign-blur
```

### Create Virtual Environment

Windows

```powershell
python -m venv .venv

.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Download MediaPipe Model

Run:

```bash
python download_model.py
```

This downloads:

```text
models/hand_landmarker.task
```

---

## Run Application

Windows

```powershell
python main.py
```

Linux

```bash
python3 main.py
```

macOS

```bash
python3 main.py
```

---

## Controls

| Key | Action           |
| --- | ---------------- |
| ESC | Exit application |

---

## Gesture Detection Logic

A peace sign is considered valid when:

| Finger | State    |
| ------ | -------- |
| Index  | Extended |
| Middle | Extended |
| Ring   | Folded   |
| Pinky  | Folded   |

The detector uses MediaPipe hand landmarks.

---

## Configuration

Settings can be changed in:

```python
config.py
```

Example:

```python
BLUR_KERNEL_SIZE = (61, 61)

MAX_HANDS = 2

SMOOTHING_WINDOW = 5
```

---

## Troubleshooting

### Webcam Cannot Be Opened

Check:

* Webcam permissions
* Camera not used by another application
* Correct camera index

Example:

```python
cv2.VideoCapture(0)
```

Try:

```python
cv2.VideoCapture(1)
```

if multiple cameras exist.

---

### Model File Missing

Error:

```text
Failed to load model
```

Solution:

```bash
python download_model.py
```

---

### Linux Camera Permission Issues

Add your user to the video group:

```bash
sudo usermod -aG video $USER
```

Logout and login again.

---

## Future Improvements

* Background blur only
* Face blur only
* Additional gestures
* Gesture recording
* Screenshot capture
* GPU acceleration
* ONNX support
* Gesture training system

---

## Technologies Used

* Python
* OpenCV
* MediaPipe Tasks
* NumPy

---

## License

MIT License

Feel free to use, modify, and distribute this project.

---

## Author

Created by hanzz using OpenCV and MediaPipe.