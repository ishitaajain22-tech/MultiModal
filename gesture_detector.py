"""
Gesture Detection Module
Compatible with MediaPipe 0.10.30+
"""

import cv2
import numpy as np
import math
import config

# MediaPipe import for newer versions (0.10.30+)
import mediapipe as mp


class GestureDetector:
    def __init__(self):
        """Initialize MediaPipe Hand tracking"""
        # Access solutions for MediaPipe 0.10.30+
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils
        
        # Initialize hand detector with explicit parameters
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=config.MAX_NUM_HANDS,
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE
        )
        
        self.results = None
        self.hand_landmarks = None
        self.current_gesture = None
        self.gesture_confidence = 0.0
        
        print("✅ MediaPipe Hands initialized successfully")
    
    def process_frame(self, frame):
        """Process a frame and detect hand landmarks"""
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        self.results = self.hands.process(rgb_frame)
        
        # Check if hand detected
        if self.results.multi_hand_landmarks:
            self.hand_landmarks = self.results.multi_hand_landmarks[0]
            return True
        else:
            self.hand_landmarks = None
            self.current_gesture = None
            return False
    
    def draw_landmarks(self, frame):
        """Draw hand landmarks on frame"""
        if self.hand_landmarks and config.SHOW_HAND_LANDMARKS:
            self.mp_draw.draw_landmarks(
                frame, 
                self.hand_landmarks, 
                self.mp_hands.HAND_CONNECTIONS
            )
    
    def get_landmark_coords(self, landmark_id, frame_shape):
        """Get pixel coordinates of a specific landmark"""
        if not self.hand_landmarks:
            return None
        
        h, w, _ = frame_shape
        landmark = self.hand_landmarks.landmark[landmark_id]
        
        return int(landmark.x * w), int(landmark.y * h)
    
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        if point1 is None or point2 is None:
            return float('inf')
        
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def is_finger_extended(self, finger_tip_id, finger_pip_id):
        """Check if a finger is extended"""
        if not self.hand_landmarks:
            return False
        
        tip = self.hand_landmarks.landmark[finger_tip_id]
        pip = self.hand_landmarks.landmark[finger_pip_id]
        
        # Finger is extended if tip is above PIP (lower y value)
        return tip.y < pip.y
    
    def detect_gesture(self, frame_shape):
        """Detect current hand gesture"""
        if not self.hand_landmarks:
            self.current_gesture = None
            self.gesture_confidence = 0.0
            return None
        
        # MediaPipe landmark IDs
        THUMB_TIP = 4
        INDEX_TIP = 8
        MIDDLE_TIP = 12
        RING_TIP = 16
        PINKY_TIP = 20
        
        INDEX_PIP = 6
        MIDDLE_PIP = 10
        RING_PIP = 14
        PINKY_PIP = 18
        
        # Get finger states
        thumb_extended = self.hand_landmarks.landmark[THUMB_TIP].x < self.hand_landmarks.landmark[THUMB_TIP - 1].x
        index_extended = self.is_finger_extended(INDEX_TIP, INDEX_PIP)
        middle_extended = self.is_finger_extended(MIDDLE_TIP, MIDDLE_PIP)
        ring_extended = self.is_finger_extended(RING_TIP, RING_PIP)
        pinky_extended = self.is_finger_extended(PINKY_TIP, PINKY_PIP)
        
        # Count extended fingers
        extended_count = sum([
            index_extended,
            middle_extended,
            ring_extended,
            pinky_extended
        ])
        
        # Get key landmark positions
        thumb_tip = self.get_landmark_coords(THUMB_TIP, frame_shape)
        index_tip = self.get_landmark_coords(INDEX_TIP, frame_shape)
        
        # Calculate pinch distance
        pinch_distance = self.calculate_distance(thumb_tip, index_tip)
        
        # Gesture Recognition Logic
        gesture = None
        confidence = 0.0
        
        # FIST: No fingers extended
        if extended_count == 0:
            gesture = config.GESTURES['FIST']
            confidence = 0.95
        
        # OPEN HAND: All fingers extended
        elif extended_count == 4 and thumb_extended:
            gesture = config.GESTURES['OPEN_HAND']
            confidence = 0.95
        
        # TWO FINGERS: Index and middle extended
        elif index_extended and middle_extended and not ring_extended and not pinky_extended:
            gesture = config.GESTURES['TWO_FINGERS']
            confidence = 0.90
        
        # POINTING: Only index extended
        elif index_extended and not middle_extended and not ring_extended and not pinky_extended:
            gesture = config.GESTURES['POINTING']
            confidence = 0.90
        
        # PINCH: Thumb and index close together
        elif pinch_distance < config.PINCH_THRESHOLD:
            gesture = config.GESTURES['PINCH']
            confidence = 0.85
        
        # Update current gesture only if confidence meets threshold
        if confidence >= config.GESTURE_CONFIDENCE_THRESHOLD:
            self.current_gesture = gesture
            self.gesture_confidence = confidence
        else:
            self.current_gesture = None
            self.gesture_confidence = 0.0
        
        return self.current_gesture
    
    def get_hand_position(self, frame_shape):
        """Get the center position of the hand"""
        if not self.hand_landmarks:
            return None
        
        # Use wrist (landmark 0) as reference point
        return self.get_landmark_coords(0, frame_shape)
    
    def get_index_finger_position(self, frame_shape):
        """Get position of index finger tip (for mouse control)"""
        if not self.hand_landmarks:
            return None
        
        return self.get_landmark_coords(8, frame_shape)
    
    def cleanup(self):
        """Release resources"""
        if self.hands:
            self.hands.close()