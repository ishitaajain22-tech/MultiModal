# 🚀 Quick Start Guide (For Beginners)

Complete step-by-step guide to get your Gesture Control System running in **10 minutes**!

---

## ✅ Prerequisites Check

Before starting, make sure you have:
- [ ] A computer with a **webcam**
- [ ] A **microphone** (built-in or external)
- [ ] **Python 3.10 or higher** installed
- [ ] **Internet connection** (for initial setup)

### How to Check Python Version

**Windows:**
1. Press `Win + R`
2. Type `cmd` and press Enter
3. Type: `python --version`

**macOS/Linux:**
1. Open Terminal
2. Type: `python3 --version`

**Result should show:** `Python 3.10.x` or higher

**Don't have Python?** Download from: https://www.python.org/downloads/

---

## 📥 Step 1: Download the Project

1. Download the entire `gesture_control_system` folder
2. Extract it to a location you can find (e.g., Desktop or Documents)
3. Remember this location!

---

## 🔧 Step 2: Open Terminal/Command Prompt

**Windows:**
- Press `Win + R`
- Type `cmd` and press Enter
- Navigate to project folder:
  ```
  cd Desktop\gesture_control_system
  ```

**macOS:**
- Press `Cmd + Space`
- Type `Terminal` and press Enter
- Navigate to project folder:
  ```
  cd ~/Desktop/gesture_control_system
  ```

**Linux:**
- Open Terminal
- Navigate to project folder:
  ```
  cd ~/Desktop/gesture_control_system
  ```

---

## 📦 Step 3: Install Dependencies

### Option A: Automatic Setup (Recommended)

Just run the setup script:

```bash
python setup.py
```

This will automatically install everything!

### Option B: Manual Installation

If automatic setup doesn't work:

```bash
# Install packages one by one
pip install opencv-python
pip install mediapipe
pip install pyautogui
pip install SpeechRecognition
pip install numpy
pip install pillow
```

**Note:** If you get "pip not found", try `pip3` instead of `pip`.

---

## ⚠️ Special Cases

### PyAudio Installation (Windows)

If you see an error about PyAudio:

1. Download the wheel file:
   - Go to: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
   - Download: `PyAudio‑0.2.14‑cp3XX‑cp3XX‑win_amd64.whl`
     (Replace XX with your Python version, e.g., 314 for Python 3.14)

2. Install it:
   ```bash
   pip install C:\Users\YourName\Downloads\PyAudio‑0.2.14‑cp314‑cp314‑win_amd64.whl
   ```

### PyAudio Installation (macOS)

```bash
brew install portaudio
pip install pyaudio
```

### PyAudio Installation (Linux)

```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

---

## ▶️ Step 4: Run the Application

```bash
python main.py
```

### First Time Running

1. **Camera Permission**: Click "Allow" when prompted
2. **Microphone Permission**: Click "Allow" when prompted
3. You should see a window with your webcam feed!

---

## 🎮 Step 5: Try It Out!

### Test Hand Detection
1. Show your **open hand** to the camera
2. You should see green lines tracking your hand
3. Top-left corner shows: `Gesture: OPEN_HAND`

### Test Mode Switching
1. Make a **fist** with your hand
2. **Hold for 2 seconds**
3. You'll see a progress bar
4. Mode will switch! (border color changes)

### Test PPT Control (Blue Border = PPT Mode)
1. Make sure you're in PPT mode
2. **Swipe your hand right** → See "Next slide" action
3. **Swipe your hand left** → See "Previous slide" action

### Test Mouse Control (Green Border = Mouse Mode)
1. Switch to Mouse mode (hold fist for 2 seconds)
2. **Point with index finger** → Cursor moves!
3. **Pinch** (thumb + index together) → Mouse click!

### Test Voice Commands
1. Say: **"search machine learning"**
2. Google search should open in your browser!
3. In PPT mode, say: **"next slide"**

---

## 🛑 How to Stop

Press `ESC` key to quit the application.

---

## 🔍 Troubleshooting

### Problem: "Could not open camera"
**Solution:**
- Close other apps using webcam (Zoom, Skype, Teams)
- Restart your computer
- Try changing `CAMERA_ID` in `config.py` to `1` or `2`

### Problem: "No hand detected"
**Solution:**
- Improve lighting (turn on lights, face a window)
- Move hand closer to camera (1-2 feet away)
- Make sure your entire hand is visible
- Use a plain background (avoid busy patterns)

### Problem: "Voice commands not working"
**Solution:**
- Check microphone is working in other apps
- Speak clearly and at normal volume
- Wait 2 seconds between commands
- Make sure you have internet connection

### Problem: "Gestures not detected"
**Solution:**
- Make clear, exaggerated gestures
- Hold gestures for at least 1 second
- Check the confidence score (should be >85%)
- Try calibration: Press `C` key

### Problem: "ImportError: No module named X"
**Solution:**
Run installation again:
```bash
pip install -r requirements.txt
```

### Problem: "Low FPS / Laggy"
**Solution:**
1. Close other heavy applications
2. Edit `config.py`:
   ```python
   CAMERA_WIDTH = 640
   CAMERA_HEIGHT = 480
   ```
3. Restart application

---

## 🎯 Tips for Best Experience

### Lighting
- ✅ Face a window or light source
- ✅ Bright, even lighting
- ❌ Don't sit with bright window behind you

### Hand Position
- ✅ 1-2 feet from camera
- ✅ Keep entire hand in frame
- ✅ Make clear, deliberate gestures
- ❌ Don't move too fast

### Background
- ✅ Plain wall or background
- ✅ Solid colors work best
- ❌ Avoid busy patterns or posters

### Voice
- ✅ Speak clearly
- ✅ Use exact command phrases
- ✅ Wait 2 seconds between commands
- ❌ Avoid background noise/music

---

## ⌨️ Keyboard Shortcuts

| Key | What It Does |
|-----|--------------|
| `ESC` | Quit application |
| `SPACE` | Pause/Resume |
| `R` | Reset to PPT mode |
| `C` | Calibration mode |

---

## 🎓 What Each Mode Does

### PPT Mode (Blue Border)
- Control PowerPoint presentations
- Swipe gestures change slides
- Voice commands: "next", "previous"
- Perfect for presentations!

### Mouse Mode (Green Border)
- Virtual mouse control
- Point to move cursor
- Pinch to click
- Touchless computer control!

---

## 📝 Next Steps

Now that it's working:

1. **Customize Settings**: Edit `config.py` for your preferences
2. **Read Full README**: See `README.md` for advanced features
3. **Practice Gestures**: Get comfortable with different gestures
4. **Try Voice Commands**: Experiment with voice control

---

## 🆘 Still Having Issues?

1. **Enable Debug Mode**:
   - Edit `config.py`
   - Change: `DEBUG_MODE = True`
   - Run again to see detailed logs

2. **Check Logs**:
   - Look in `logs/` folder
   - Find the latest log file
   - Share errors if asking for help

3. **Test Each Component**:
   ```bash
   # Test camera
   python -c "import cv2; print('Camera OK' if cv2.VideoCapture(0).isOpened() else 'Camera FAIL')"
   
   # Test hand tracking
   python -c "import mediapipe; print('MediaPipe OK')"
   
   # Test voice
   python -c "import speech_recognition; print('Voice OK')"
   ```

---

## ✅ Success Checklist

Before using in a real presentation, verify:

- [ ] Hand detection works smoothly
- [ ] Gestures are recognized reliably
- [ ] Mode switching works (hold fist)
- [ ] PPT swipe gestures work
- [ ] Voice commands work
- [ ] FPS is >20 (shown top-left)
- [ ] No lag or freezing

---

**You're all set! Enjoy your gesture control system!** 🎉

For more details, see the full **README.md** file.
