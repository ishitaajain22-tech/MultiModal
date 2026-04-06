"""
Configuration file for Gesture Control System
All system parameters and settings
"""

# ==================== CAMERA SETTINGS ====================
CAMERA_ID = 0  # Default webcam (change to 1, 2 if you have multiple cameras)
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
TARGET_FPS = 30

# ==================== HAND TRACKING SETTINGS ====================
MAX_NUM_HANDS = 1  # Single hand tracking
MIN_DETECTION_CONFIDENCE = 0.7  # Minimum confidence to detect hand
MIN_TRACKING_CONFIDENCE = 0.7   # Minimum confidence to track hand

# ==================== GESTURE RECOGNITION ====================
GESTURE_CONFIDENCE_THRESHOLD = 0.85  # Only trigger if gesture is 85%+ confident

# Supported Gestures
GESTURES = {
    'FIST': 'fist',
    'OPEN_HAND': 'open_hand',
    'TWO_FINGERS': 'two_fingers',
    'PINCH': 'pinch',
    'POINTING': 'pointing'
}

# ==================== MODE SETTINGS ====================
MODES = {
    'PPT': {'name': 'PPT Control', 'color': (255, 100, 100)},      # Blue
    'MOUSE': {'name': 'Mouse Control', 'color': (100, 255, 100)},   # Green
}

DEFAULT_MODE = 'PPT'

# ==================== COOLDOWN TIMERS (seconds) ====================
MODE_SWITCH_COOLDOWN = 5.0      # Prevent accidental mode switches
PPT_SLIDE_COOLDOWN = 1.5        # Prevent double slide changes
MOUSE_CLICK_COOLDOWN = 0.5      # Allow rapid clicks if needed
VOICE_COMMAND_COOLDOWN = 2.0    # Prevent echo triggers
GESTURE_HOLD_TIME = 2.0         # Time to hold fist for mode switch

# ==================== PPT CONTROL SETTINGS ====================
PPT_SWIPE_THRESHOLD = 100  # Pixels to move for slide change
PPT_SWIPE_DIRECTION = 'horizontal'  # 'horizontal' or 'vertical'

# ==================== MOUSE CONTROL SETTINGS ====================
MOUSE_SMOOTHING = 5  # Higher = smoother but slower response
MOUSE_SPEED_MULTIPLIER = 1.5  # Adjust mouse sensitivity
PINCH_THRESHOLD = 30  # Distance threshold for pinch detection (pixels)

# ==================== VOICE RECOGNITION SETTINGS ====================
VOICE_ENABLED = True
VOICE_LANGUAGE = 'en-US'  # Language for voice recognition
VOICE_TIMEOUT = 3  # Seconds to wait for voice input
VOICE_PHRASE_TIME_LIMIT = 5  # Max seconds for a single phrase

# Voice Commands (case-insensitive)
VOICE_COMMANDS = {
    'next': ['next', 'next slide', 'forward'],
    'previous': ['previous', 'previous slide', 'back', 'go back'],
    'search': ['search', 'google', 'look up'],
}

# ==================== UI OVERLAY SETTINGS ====================
SHOW_OVERLAY = True
SHOW_HAND_LANDMARKS = True
SHOW_FPS = True
FONT_SCALE = 0.7
FONT_THICKNESS = 2
TEXT_COLOR = (255, 255, 255)
BG_COLOR = (0, 0, 0)

# UI Positions (x, y)
MODE_DISPLAY_POS = (20, 40)
GESTURE_DISPLAY_POS = (20, 80)
FPS_DISPLAY_POS = (20, 120)
STATUS_DISPLAY_POS = (20, 160)

# ==================== FATIGUE DETECTION ====================
FATIGUE_WARNING_TIME = 300  # 5 minutes (300 seconds)
FATIGUE_WARNING_MESSAGE = "Take a break! Hand detected for 5+ minutes"

# ==================== SESSION LOGGING ====================
ENABLE_LOGGING = True
LOG_DIRECTORY = 'logs'
LOG_FILENAME_FORMAT = 'session_%Y%m%d_%H%M%S.log'

# Log what to track
LOG_GESTURES = True
LOG_MODE_SWITCHES = True
LOG_VOICE_COMMANDS = True
LOG_PERFORMANCE = True  # FPS, latency, etc.

# ==================== CALIBRATION SETTINGS ====================
CALIBRATION_REQUIRED = False  # Set to True to force calibration on first run
CALIBRATION_SAMPLES = 30  # Number of frames to sample during calibration
CALIBRATION_FILE = 'user_calibration.json'

# ==================== PERFORMANCE SETTINGS ====================
SKIP_FRAME_PROCESSING = False  # Set to True to process every other frame (2x speed)
MAX_HAND_DETECTION_RETRIES = 3  # Retries before showing "No hand detected"

# ==================== DEBUG SETTINGS ====================
DEBUG_MODE = False  # Set to True for verbose logging
SHOW_DEBUG_WINDOW = True  # Show webcam feed window

# ==================== SCREEN RESOLUTION (auto-detected at runtime) ====================
# These will be set automatically by the system
SCREEN_WIDTH = None
SCREEN_HEIGHT = None
