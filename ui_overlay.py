"""
UI Overlay Module
Handles visual feedback and on-screen display
"""

import cv2
import time
import config


class UIOverlay:
    def __init__(self):
        """Initialize UI overlay"""
        self.fps_counter = FPSCounter()
        
    def draw(self, frame, mode_manager, gesture_detector, voice_handler=None):
        """
        Draw UI overlay on frame
        
        Args:
            frame: OpenCV frame
            mode_manager: ModeManager instance
            gesture_detector: GestureDetector instance
            voice_handler: VoiceHandler instance (optional)
            
        Returns:
            frame: Frame with overlay drawn
        """
        if not config.SHOW_OVERLAY:
            return frame
        
        # Update FPS
        self.fps_counter.update()
        
        # Draw mode indicator
        self._draw_mode_indicator(frame, mode_manager)
        
        # Draw gesture indicator
        self._draw_gesture_indicator(frame, gesture_detector)
        
        # Draw FPS counter
        if config.SHOW_FPS:
            self._draw_fps(frame)
        
        # Draw fist hold progress (for mode switching)
        self._draw_mode_switch_progress(frame, mode_manager)
        
        # Draw fatigue warning if needed
        self._draw_fatigue_warning(frame, mode_manager)
        
        # Draw voice command feedback
        if voice_handler:
            self._draw_voice_feedback(frame, voice_handler)
        
        # Draw colored border indicating current mode
        self._draw_mode_border(frame, mode_manager)
        
        return frame
    
    def _draw_mode_indicator(self, frame, mode_manager):
        """Draw current mode indicator"""
        mode_info = mode_manager.get_mode_info()
        mode_name = mode_info.get('name', 'Unknown')
        
        text = f"Mode: {mode_name}"
        self._draw_text(frame, text, config.MODE_DISPLAY_POS, size=1.0, bold=True)
    
    def _draw_gesture_indicator(self, frame, gesture_detector):
        """Draw detected gesture"""
        gesture = gesture_detector.current_gesture
        confidence = gesture_detector.gesture_confidence
        
        if gesture:
            text = f"Gesture: {gesture.upper()} ({confidence:.0%})"
            color = (100, 255, 100)  # Green
        else:
            text = "Gesture: None"
            color = (150, 150, 150)  # Gray
        
        self._draw_text(frame, text, config.GESTURE_DISPLAY_POS, color=color)
    
    def _draw_fps(self, frame):
        """Draw FPS counter"""
        fps = self.fps_counter.get_fps()
        text = f"FPS: {fps:.1f}"
        
        # Color based on performance
        if fps >= 25:
            color = (100, 255, 100)  # Green
        elif fps >= 15:
            color = (100, 255, 255)  # Yellow
        else:
            color = (100, 100, 255)  # Red
        
        self._draw_text(frame, text, config.FPS_DISPLAY_POS, color=color)
    
    def _draw_mode_switch_progress(self, frame, mode_manager):
        """Draw progress bar for mode switching (when holding fist)"""
        progress = mode_manager.get_fist_hold_progress()
        
        if progress > 0:
            # Draw progress bar
            bar_width = 200
            bar_height = 20
            x = (frame.shape[1] - bar_width) // 2
            y = 50
            
            # Background
            cv2.rectangle(frame, (x, y), (x + bar_width, y + bar_height), 
                         (50, 50, 50), -1)
            
            # Progress fill
            fill_width = int(bar_width * progress)
            cv2.rectangle(frame, (x, y), (x + fill_width, y + bar_height),
                         (100, 255, 100), -1)
            
            # Border
            cv2.rectangle(frame, (x, y), (x + bar_width, y + bar_height),
                         (255, 255, 255), 2)
            
            # Text
            text = "Hold to switch mode..."
            text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
            text_x = x + (bar_width - text_size[0]) // 2
            text_y = y - 10
            cv2.putText(frame, text, (text_x, text_y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    def _draw_fatigue_warning(self, frame, mode_manager):
        """Draw fatigue warning message"""
        if mode_manager.fatigue_warning_shown:
            text = config.FATIGUE_WARNING_MESSAGE
            
            # Draw semi-transparent background
            overlay = frame.copy()
            cv2.rectangle(overlay, (0, frame.shape[0] - 60), 
                         (frame.shape[1], frame.shape[0]), 
                         (0, 0, 0), -1)
            cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
            
            # Draw warning text
            text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0]
            text_x = (frame.shape[1] - text_size[0]) // 2
            text_y = frame.shape[0] - 20
            
            cv2.putText(frame, text, (text_x, text_y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
    
    def _draw_voice_feedback(self, frame, voice_handler):
        """Draw last voice command"""
        last_command = voice_handler.get_last_command()
        
        if last_command:
            text = f"Voice: '{last_command}'"
            pos = config.STATUS_DISPLAY_POS
            self._draw_text(frame, text, pos, color=(255, 200, 100))
    
    def _draw_mode_border(self, frame, mode_manager):
        """Draw colored border indicating current mode"""
        mode_info = mode_manager.get_mode_info()
        color = mode_info.get('color', (255, 255, 255))
        
        thickness = 5
        h, w = frame.shape[:2]
        
        # Draw border
        cv2.rectangle(frame, (0, 0), (w-1, h-1), color, thickness)
    
    def _draw_text(self, frame, text, position, color=None, size=None, bold=False):
        """
        Helper function to draw text with background
        
        Args:
            frame: OpenCV frame
            text: Text to display
            position: (x, y) position
            color: Text color (BGR)
            size: Font size multiplier
            bold: Whether to use bold text
        """
        if color is None:
            color = config.TEXT_COLOR
        
        if size is None:
            size = config.FONT_SCALE
        
        thickness = config.FONT_THICKNESS if not bold else config.FONT_THICKNESS + 1
        
        # Get text size
        text_size, baseline = cv2.getTextSize(
            text, 
            cv2.FONT_HERSHEY_SIMPLEX, 
            size, 
            thickness
        )
        
        # Draw background
        x, y = position
        cv2.rectangle(
            frame,
            (x - 5, y - text_size[1] - 5),
            (x + text_size[0] + 5, y + 5),
            config.BG_COLOR,
            -1
        )
        
        # Draw text
        cv2.putText(
            frame,
            text,
            position,
            cv2.FONT_HERSHEY_SIMPLEX,
            size,
            color,
            thickness
        )


class FPSCounter:
    """Helper class to calculate FPS"""
    
    def __init__(self):
        self.frame_times = []
        self.max_samples = 30
    
    def update(self):
        """Update with current frame time"""
        current_time = time.time()
        self.frame_times.append(current_time)
        
        # Keep only recent samples
        if len(self.frame_times) > self.max_samples:
            self.frame_times.pop(0)
    
    def get_fps(self):
        """Calculate and return current FPS"""
        if len(self.frame_times) < 2:
            return 0.0
        
        time_diff = self.frame_times[-1] - self.frame_times[0]
        if time_diff > 0:
            fps = (len(self.frame_times) - 1) / time_diff
            return fps
        
        return 0.0
