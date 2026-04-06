"""
Mode Manager Module
Handles state transitions and mode switching logic
"""

import time
import config


class ModeManager:
    def __init__(self):
        """Initialize mode manager"""
        self.current_mode = config.DEFAULT_MODE
        self.previous_mode = None
        
        # Cooldown tracking
        self.last_mode_switch_time = 0
        self.last_action_time = {}
        
        # Mode switch gesture tracking
        self.fist_hold_start_time = None
        self.is_holding_fist = False
        
        # Fatigue tracking
        self.hand_detected_start_time = None
        self.total_hand_time = 0
        self.fatigue_warning_shown = False
        
    def can_switch_mode(self):
        """Check if enough time has passed to allow mode switch"""
        current_time = time.time()
        time_since_last_switch = current_time - self.last_mode_switch_time
        
        return time_since_last_switch >= config.MODE_SWITCH_COOLDOWN
    
    def update_fist_gesture(self, gesture):
        """
        Track fist gesture for mode switching
        
        Args:
            gesture: Current detected gesture
            
        Returns:
            bool: True if mode should switch
        """
        current_time = time.time()
        
        # Check if fist gesture detected
        if gesture == config.GESTURES['FIST']:
            # Start tracking if not already holding
            if not self.is_holding_fist:
                self.fist_hold_start_time = current_time
                self.is_holding_fist = True
            
            # Check if held long enough
            hold_duration = current_time - self.fist_hold_start_time
            if hold_duration >= config.GESTURE_HOLD_TIME and self.can_switch_mode():
                # Reset tracking
                self.is_holding_fist = False
                self.fist_hold_start_time = None
                return True
        else:
            # Reset if gesture changed
            self.is_holding_fist = False
            self.fist_hold_start_time = None
        
        return False
    
    def switch_mode(self):
        """Switch to next mode in cycle"""
        if not self.can_switch_mode():
            return False
        
        modes_list = list(config.MODES.keys())
        current_index = modes_list.index(self.current_mode)
        next_index = (current_index + 1) % len(modes_list)
        
        self.previous_mode = self.current_mode
        self.current_mode = modes_list[next_index]
        self.last_mode_switch_time = time.time()
        
        return True
    
    def get_mode_info(self):
        """
        Get current mode information
        
        Returns:
            dict: Mode information (name, color)
        """
        return config.MODES.get(self.current_mode, {})
    
    def can_perform_action(self, action_name, cooldown):
        """
        Check if enough time has passed to perform an action
        
        Args:
            action_name: Name of the action (e.g., 'ppt_slide', 'mouse_click')
            cooldown: Cooldown time in seconds
            
        Returns:
            bool: True if action can be performed
        """
        current_time = time.time()
        last_time = self.last_action_time.get(action_name, 0)
        
        if current_time - last_time >= cooldown:
            self.last_action_time[action_name] = current_time
            return True
        
        return False
    
    def update_fatigue_tracking(self, hand_detected):
        """
        Track hand detection time for fatigue warning
        
        Args:
            hand_detected: bool indicating if hand is currently detected
            
        Returns:
            bool: True if fatigue warning should be shown
        """
        current_time = time.time()
        
        if hand_detected:
            # Start tracking if not already
            if self.hand_detected_start_time is None:
                self.hand_detected_start_time = current_time
            
            # Calculate total time hand has been detected
            self.total_hand_time = current_time - self.hand_detected_start_time
            
            # Check if warning threshold reached
            if self.total_hand_time >= config.FATIGUE_WARNING_TIME and not self.fatigue_warning_shown:
                self.fatigue_warning_shown = True
                return True
        else:
            # Reset tracking when hand is not detected
            self.hand_detected_start_time = None
            self.total_hand_time = 0
            self.fatigue_warning_shown = False
        
        return False
    
    def get_fist_hold_progress(self):
        """
        Get progress of fist hold gesture (for UI feedback)
        
        Returns:
            float: Progress from 0.0 to 1.0
        """
        if not self.is_holding_fist or self.fist_hold_start_time is None:
            return 0.0
        
        current_time = time.time()
        hold_duration = current_time - self.fist_hold_start_time
        progress = min(hold_duration / config.GESTURE_HOLD_TIME, 1.0)
        
        return progress
    
    def reset(self):
        """Reset all tracking and return to default mode"""
        self.current_mode = config.DEFAULT_MODE
        self.previous_mode = None
        self.last_mode_switch_time = 0
        self.last_action_time.clear()
        self.fist_hold_start_time = None
        self.is_holding_fist = False
        self.hand_detected_start_time = None
        self.total_hand_time = 0
        self.fatigue_warning_shown = False
