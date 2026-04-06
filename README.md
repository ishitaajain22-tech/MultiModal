# 🔥 Gesture Control System

A **hardcore multimodal control system** that uses hand gestures and voice commands to control your computer. Control PowerPoint presentations and your mouse cursor without touching anything!

## ✨ Features

- **🖐️ Hand Tracking**: Real-time hand detection with 21 landmark points
- **👁️ Gesture Recognition**: Detect fist, open hand, pinch, pointing, and more
- **🎤 Voice Commands**: Control with your voice (works across all modes)
- **🔄 Two Control Modes**:
  - **PPT Mode**: Navigate presentations with gestures and voice
  - **Mouse Mode**: Virtual mouse control with gesture-based clicking
- **🧠 Smart Features**:
  - Hand fatigue detection (warns after 5 minutes)
  - Gesture confidence filtering (85%+ threshold)
  - Session logging and analytics
  - Hand calibration for improved accuracy
  - Cooldown system to prevent accidental triggers

---

## 📋 Requirements

- **Python 3.14.x** (or 3.10+)
- **Webcam** (built-in or external)
- **Microphone** (for voice commands)
- **Operating System**: Windows, macOS, or Linux

---

## 🚀 Installation Guide

### Step 1: Clone or Download

Download this project folder to your computer.

### Step 2: Create Virtual Environment (Recommended)

```bash
# Navigate to project folder
cd gesture_control_system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note for PyAudio (Windows users):**
If PyAudio installation fails, download the wheel file:
1. Go to: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
2. Download the appropriate `.whl` file for Python 3.14
3. Install: `pip install PyAudio‑0.2.14‑cp314‑cp314‑win_amd64.whl`

### Step 4: Verify Installation

```bash
python -c "import cv2, mediapipe, speech_recognition; print('✓ All dependencies installed!')"
```

---

## 🎮 Usage

### Quick Start

```bash
python main.py
```

### First Time Setup

1. **Camera Permission**: Grant camera access when prompted
2. **Microphone Permission**: Grant microphone access for voice commands
3. **Calibration (Optional)**: Press `C` to calibrate for your hand size

### Controls

| Key | Action |
|-----|--------|
| `ESC` | Quit application |
| `SPACE` | Pause/Resume |
| `R` | Reset to default mode |
| `C` | Enter calibration mode |

---

## 🖐️ Gestures Guide

### Mode Switching
- **FIST (hold 2 seconds)**: Cycle through modes (PPT → Mouse → PPT...)
- Visual progress bar shows when switching

### PPT Mode (Blue Border)
- **Swipe Right**: Next slide
- **Swipe Left**: Previous slide

### Mouse Mode (Green Border)
- **Pointing Gesture**: Move cursor (tracks index finger)
- **Pinch (thumb + index)**: Click

---

## 🎤 Voice Commands

Voice commands work in **ALL modes**:

| Command | Action |
|---------|--------|
| "next" or "next slide" | Next slide (PPT mode) |
| "previous" or "back" | Previous slide (PPT mode) |
| "search [query]" | Google search (e.g., "search machine learning") |

**Examples:**
- "next slide"
- "go back"
- "search gesture recognition"
- "google computer vision"

---

## ⚙️ Configuration

Edit `config.py` to customize:

### Camera Settings
```python
CAMERA_ID = 0  # Change if you have multiple cameras
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
```

### Gesture Sensitivity
```python
GESTURE_CONFIDENCE_THRESHOLD = 0.85  # Higher = more strict
PPT_SWIPE_THRESHOLD = 100  # Pixels to swipe for slide change
PINCH_THRESHOLD = 30  # Distance for pinch detection
```

### Cooldown Timers
```python
MODE_SWITCH_COOLDOWN = 5.0  # Seconds
PPT_SLIDE_COOLDOWN = 1.5
MOUSE_CLICK_COOLDOWN = 0.5
```

### Mouse Control
```python
MOUSE_SMOOTHING = 5  # Higher = smoother (but slower)
MOUSE_SPEED_MULTIPLIER = 1.5  # Adjust sensitivity
```

### Debug Mode
```python
DEBUG_MODE = True  # Enable verbose logging
SHOW_DEBUG_WINDOW = True  # Show webcam feed
```

---

## 📊 Session Logging

The system automatically logs:
- All detected gestures with confidence scores
- Mode switches with timestamps
- Voice commands
- Performance metrics (FPS)

**Log Location**: `logs/` folder

**View Session Summary**:
After each session, check `logs/session_YYYYMMDD_HHMMSS_summary.json`

---

## 🎯 Tips for Best Performance

### Hand Detection
- ✅ Good lighting (face a window or light source)
- ✅ Plain background (avoid busy patterns)
- ✅ Keep hand 1-2 feet from camera
- ❌ Avoid backlighting (don't sit in front of bright window)

### Gesture Recognition
- ✅ Make clear, deliberate gestures
- ✅ Hold gestures for 1 second
- ✅ Keep hand within camera frame
- ❌ Avoid rapid movements

### Voice Commands
- ✅ Speak clearly and at normal volume
- ✅ Wait for 2 seconds between commands (cooldown)
- ✅ Use exact command phrases
- ❌ Avoid background noise

### Performance
- ✅ Close other webcam applications
- ✅ Ensure good CPU performance (close heavy apps)
- ✅ Target 20-30 FPS for smooth operation

---

## 🔧 Troubleshooting

### Camera Not Working
```
ERROR: Could not open camera!
```
**Solution:**
- Close other apps using webcam (Zoom, Skype, etc.)
- Try different `CAMERA_ID` in config.py (0, 1, 2...)
- Check camera permissions in system settings

### PyAudio Installation Error
```
ERROR: Failed building wheel for pyaudio
```
**Solution (Windows):**
Download prebuilt wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

**Solution (macOS):**
```bash
brew install portaudio
pip install pyaudio
```

**Solution (Linux):**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

### No Hand Detected
- Ensure good lighting
- Move hand closer to camera
- Check if hand is fully visible
- Adjust `MIN_DETECTION_CONFIDENCE` in config.py

### Voice Not Working
- Check microphone permissions
- Test microphone in other apps
- Adjust `VOICE_TIMEOUT` in config.py
- Enable `DEBUG_MODE` to see recognition attempts

### Poor FPS Performance
- Lower camera resolution in config.py:
  ```python
  CAMERA_WIDTH = 640
  CAMERA_HEIGHT = 480
  ```
- Enable frame skipping:
  ```python
  SKIP_FRAME_PROCESSING = True
  ```

---

## 📦 Creating Executable (Optional)

To create a standalone `.exe` file (no Python needed):

### Install PyInstaller
```bash
pip install pyinstaller
```

### Create Executable
```bash
pyinstaller --onefile --windowed --add-data "config.py;." main.py
```

**Output**: `dist/main.exe`

**Note**: Executable will be ~150MB due to included libraries.

---

## 🏗️ Project Structure

```
gesture_control_system/
├── main.py                      # Entry point
├── config.py                    # Configuration
├── gesture_detector.py          # Hand tracking
├── mode_manager.py              # State management
├── voice_handler.py             # Voice recognition
├── ui_overlay.py                # Visual feedback
├── controllers/
│   ├── __init__.py
│   ├── ppt_controller.py       # PPT control
│   └── mouse_controller.py     # Mouse control
├── utils/
│   ├── __init__.py
│   ├── logger.py               # Session logging
│   └── calibration.py          # Hand calibration
├── requirements.txt             # Dependencies
├── README.md                    # This file
└── logs/                        # Auto-created logs
```

---

## 🧪 Testing

### Test Hand Detection
```bash
python -c "from gesture_detector import GestureDetector; print('✓ Gesture detector OK')"
```

### Test Voice Recognition
```bash
python -c "import speech_recognition as sr; r = sr.Recognizer(); print('✓ Voice OK')"
```

### Test Full System
```bash
python main.py
```
Press `ESC` to quit after verifying everything works.

---

## 🎓 How It Works

### 1. Hand Tracking
- Uses **MediaPipe Hands** (Google's ML solution)
- Detects 21 3D landmarks on hand
- Runs at 20-30 FPS on average hardware

### 2. Gesture Recognition
- Analyzes finger positions (extended vs. folded)
- Calculates distances between landmarks
- Applies confidence threshold (85%+)

### 3. Mode Management
- State machine with cooldown timers
- Prevents accidental triggers
- Tracks fatigue for user health

### 4. Voice Recognition
- Uses Google Speech Recognition API
- Continuous background listening
- Processes commands in real-time

### 5. Control Simulation
- Uses `pyautogui` for keyboard/mouse control
- Simulates real user input
- Works with any application

---

## 🔐 Privacy & Security

- ✅ All processing is **100% local** (no cloud upload)
- ✅ Camera feed is **never saved** or transmitted
- ✅ Voice commands use Google API (online) - can be disabled
- ✅ Session logs are **local only** (optional feature)

**To disable voice entirely:**
```python
# In config.py
VOICE_ENABLED = False
```

---

## 🐛 Known Issues

1. **Voice Recognition Requires Internet**: Google Speech API is online-only
   - *Workaround*: Use offline library (PocketSphinx) - edit `voice_handler.py`

2. **Mouse Control Less Accurate Than Real Mouse**
   - *Expected*: Gesture-based control has inherent jitter
   - *Tip*: Increase `MOUSE_SMOOTHING` in config.py

3. **Fatigue Warning Might Be Annoying**
   - *Solution*: Disable in config.py:
     ```python
     FATIGUE_WARNING_TIME = 9999999  # Effectively disabled
     ```

---

## 📝 License

This project is **open source** - free to use, modify, and distribute.

---

## 🙏 Credits

Built with:
- **MediaPipe** (Google) - Hand tracking
- **OpenCV** - Computer vision
- **SpeechRecognition** - Voice commands
- **PyAutoGUI** - System control

---

## 📧 Support

Having issues? Check:
1. Troubleshooting section above
2. Enable `DEBUG_MODE` in config.py
3. Check `logs/` folder for errors

---

## 🚀 Future Enhancements

Potential additions:
- [ ] Two-hand support (more gestures)
- [ ] Custom gesture training
- [ ] Browser automation mode
- [ ] Gaming control mode
- [ ] Gesture macro recording

---

**Happy Gesturing!** 🖐️✨
