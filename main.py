"""
Gesture Control System - Main Entry Point
A hardcore multimodal control system using hand gestures and voice commands
"""

import cv2
import pyautogui
import sys
import config
from gesture_detector import GestureDetector
from mode_manager import ModeManager
from controllers.ppt_controller import PPTController
from controllers.mouse_controller import MouseController
from voice_handler import VoiceHandler
from ui_overlay import UIOverlay
from utils.logger import SessionLogger
from utils.calibration import HandCalibration, CalibrationUI


class GestureControlSystem:
    def __init__(self):
        """Initialize the gesture control system"""
        print("=" * 60)
        print("GESTURE CONTROL SYSTEM - INITIALIZING")
        print("=" * 60)
        
        # Get screen dimensions
        screen_size = pyautogui.size()
        config.SCREEN_WIDTH = screen_size.width
        config.SCREEN_HEIGHT = screen_size.height
        print(f"Screen resolution: {config.SCREEN_WIDTH}x{config.SCREEN_HEIGHT}")
        
        # Initialize camera
        print(f"Initializing camera (ID: {config.CAMERA_ID})...")
        self.camera = cv2.VideoCapture(config.CAMERA_ID)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        self.camera.set(cv2.CAP_PROP_FPS, config.TARGET_FPS)
        
        if not self.camera.isOpened():
            print("ERROR: Could not open camera!")
            sys.exit(1)
        
        print("✓ Camera initialized")
        
        # Initialize core components
        print("Initializing gesture detector...")
        self.gesture_detector = GestureDetector()
        print("✓ Gesture detector ready")
        
        print("Initializing mode manager...")
        self.mode_manager = ModeManager()
        print("✓ Mode manager ready")
        
        # Initialize controllers
        print("Initializing controllers...")
        self.ppt_controller = PPTController(self.mode_manager)
        self.mouse_controller = MouseController(
            self.mode_manager,
            config.SCREEN_WIDTH,
            config.SCREEN_HEIGHT
        )
        print("✓ Controllers ready")
        
        # Initialize voice handler
        print("Initializing voice recognition...")
        self.voice_handler = VoiceHandler(self.mode_manager)
        self.voice_handler.set_ppt_callback(self.ppt_controller.handle_voice_command)
        print("✓ Voice handler ready")
        
        # Initialize UI overlay
        self.ui_overlay = UIOverlay()
        
        # Initialize session logger
        if config.ENABLE_LOGGING:
            print("Initializing session logger...")
            self.session_logger = SessionLogger()
            print("✓ Logger ready")
        else:
            self.session_logger = None
        
        # Initialize calibration
        self.calibration = HandCalibration()
        self.calibration_mode = self.calibration.needs_calibration()
        
        # System state
        self.running = False
        self.paused = False
        
        print("=" * 60)
        print("SYSTEM READY!")
        print("=" * 60)
        self._print_instructions()
    
    def _print_instructions(self):
        """Print usage instructions"""
        print("\nCONTROLS:")
        print("  ESC       - Quit application")
        print("  SPACE     - Pause/Resume")
        print("  R         - Reset to default mode")
        print("  C         - Calibration mode")
        print("\nGESTURES:")
        print("  FIST (hold 2s) - Switch mode")
        print("  SWIPE         - PPT: Next/Previous slide")
        print("  POINTING      - Mouse: Move cursor")
        print("  PINCH         - Mouse: Click")
        print("\nVOICE COMMANDS:")
        print("  'next'/'previous'  - PPT navigation")
        print("  'search [query]'   - Google search")
        print("\nMODES:")
        for mode_key, mode_info in config.MODES.items():
            print(f"  {mode_info['name']}")
        print()
    
    def run(self):
        """Main system loop"""
        self.running = True
        
        # Start voice recognition
        if config.VOICE_ENABLED:
            self.voice_handler.start_listening()
        
        print("Starting main loop...")
        print("Show your hand to begin!\n")
        
        try:
            while self.running:
                # Read frame from camera
                ret, frame = self.camera.read()
                
                if not ret:
                    print("ERROR: Failed to read from camera")
                    break
                
                # Flip frame horizontally for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Handle calibration mode
                if self.calibration_mode:
                    self._handle_calibration(frame)
                    continue
                
                # Process frame (skip if paused)
                if not self.paused:
                    self._process_frame(frame)
                
                # Draw UI overlay
                frame = self.ui_overlay.draw(
                    frame,
                    self.mode_manager,
                    self.gesture_detector,
                    self.voice_handler
                )
                
                # Draw hand landmarks
                self.gesture_detector.draw_landmarks(frame)
                
                # Display frame
                if config.SHOW_DEBUG_WINDOW:
                    cv2.imshow('Gesture Control System', frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                self._handle_keyboard(key)
        
        except KeyboardInterrupt:
            print("\nInterrupted by user")
        
        except Exception as e:
            print(f"\nERROR: {e}")
            if config.DEBUG_MODE:
                import traceback
                traceback.print_exc()
        
        finally:
            self.cleanup()
    
    def _process_frame(self, frame):
        """Process a single frame"""
        # Detect hand and gestures
        hand_detected = self.gesture_detector.process_frame(frame)
        
        # Update fatigue tracking
        show_fatigue_warning = self.mode_manager.update_fatigue_tracking(hand_detected)
        if show_fatigue_warning and config.DEBUG_MODE:
            print("[System] Fatigue warning!")
        
        if not hand_detected:
            return
        
        # Detect gesture
        gesture = self.gesture_detector.detect_gesture(frame.shape)
        
        # Log gesture if enabled
        if self.session_logger and gesture:
            self.session_logger.log_gesture(
                gesture,
                self.gesture_detector.gesture_confidence
            )
        
        # Check for mode switch (fist hold)
        if self.mode_manager.update_fist_gesture(gesture):
            old_mode = self.mode_manager.current_mode
            if self.mode_manager.switch_mode():
                new_mode = self.mode_manager.current_mode
                print(f"\n>>> MODE SWITCHED: {old_mode} -> {new_mode}")
                
                # Log mode switch
                if self.session_logger:
                    self.session_logger.log_mode_switch(old_mode, new_mode)
                
                # Reset controllers
                self.ppt_controller.reset()
                self.mouse_controller.reset()
        
        # Route to appropriate controller based on mode
        current_mode = self.mode_manager.current_mode
        
        if current_mode == 'PPT':
            # PPT control mode
            hand_position = self.gesture_detector.get_hand_position(frame.shape)
            self.ppt_controller.handle_gesture(gesture, hand_position)
        
        elif current_mode == 'MOUSE':
            # Mouse control mode
            finger_position = self.gesture_detector.get_index_finger_position(frame.shape)
            self.mouse_controller.handle_gesture(gesture, finger_position, frame.shape)
        
        # Log performance metrics
        if self.session_logger:
            fps = self.ui_overlay.fps_counter.get_fps()
            self.session_logger.log_performance(fps)
    
    def _handle_calibration(self, frame):
        """Handle calibration mode"""
        # Show calibration instructions
        frame = CalibrationUI.show_instructions(frame)
        
        # Process hand detection
        hand_detected = self.gesture_detector.process_frame(frame)
        
        if hand_detected:
            # Draw hand landmarks
            self.gesture_detector.draw_landmarks(frame)
            
            # Perform calibration
            if self.calibration.calibrate(self.gesture_detector, frame):
                # Show success message
                frame = CalibrationUI.show_success(frame)
                cv2.imshow('Gesture Control System', frame)
                cv2.waitKey(2000)  # Show success for 2 seconds
                
                # Exit calibration mode
                self.calibration_mode = False
                print("\n✓ Calibration complete!")
        
        # Display frame
        cv2.imshow('Gesture Control System', frame)
    
    def _handle_keyboard(self, key):
        """Handle keyboard input"""
        # ESC - Quit
        if key == 27:
            print("\nShutting down...")
            self.running = False
        
        # SPACE - Pause/Resume
        elif key == ord(' '):
            self.paused = not self.paused
            status = "PAUSED" if self.paused else "RESUMED"
            print(f"\n>>> System {status}")
        
        # R - Reset
        elif key == ord('r') or key == ord('R'):
            self.mode_manager.reset()
            self.ppt_controller.reset()
            self.mouse_controller.reset()
            print("\n>>> System RESET to default mode")
        
        # C - Calibration
        elif key == ord('c') or key == ord('C'):
            self.calibration_mode = True
            self.calibration.reset_calibration()
            print("\n>>> Entering CALIBRATION mode")
    
    def cleanup(self):
        """Clean up resources"""
        print("\nCleaning up...")
        
        # Stop voice recognition
        if config.VOICE_ENABLED:
            self.voice_handler.cleanup()
        
        # Release camera
        if self.camera:
            self.camera.release()
        
        # Close windows
        cv2.destroyAllWindows()
        
        # Cleanup gesture detector
        self.gesture_detector.cleanup()
        
        # Save session log
        if self.session_logger:
            self.session_logger.cleanup()
            summary = self.session_logger.get_session_summary()
            print("\nSESSION SUMMARY:")
            print(f"  Duration: {summary['session_duration']:.1f}s")
            print(f"  Gestures detected: {summary['gestures_detected']}")
            print(f"  Mode switches: {summary['mode_switches']}")
            print(f"  Voice commands: {summary['voice_commands']}")
            print(f"  Total actions: {summary['actions']}")
        
        print("\n" + "=" * 60)
        print("SYSTEM SHUTDOWN COMPLETE")
        print("=" * 60)


def main():
    """Entry point"""
    try:
        system = GestureControlSystem()
        system.run()
    
    except Exception as e:
        print(f"\nFATAL ERROR: {e}")
        if config.DEBUG_MODE:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
