"""
Voice Handler Module
Handles voice recognition and command processing
"""

import speech_recognition as sr
import threading
import webbrowser
import config


class VoiceHandler:
    def __init__(self, mode_manager):
        """
        Initialize voice handler
        
        Args:
            mode_manager: ModeManager instance
        """
        self.mode_manager = mode_manager
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Voice recognition state
        self.is_listening = False
        self.listen_thread = None
        self.last_command = None
        
        # Callback functions for different controllers
        self.ppt_callback = None
        self.mouse_callback = None
        
        # Adjust for ambient noise
        self._calibrate_microphone()
    
    def _calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        try:
            with self.microphone as source:
                if config.DEBUG_MODE:
                    print("[Voice] Calibrating microphone for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                if config.DEBUG_MODE:
                    print("[Voice] Microphone calibrated")
        except Exception as e:
            if config.DEBUG_MODE:
                print(f"[Voice] Calibration error: {e}")
    
    def set_ppt_callback(self, callback):
        """Set callback function for PPT controller"""
        self.ppt_callback = callback
    
    def set_mouse_callback(self, callback):
        """Set callback function for mouse controller"""
        self.mouse_callback = callback
    
    def start_listening(self):
        """Start background voice recognition"""
        if not config.VOICE_ENABLED or self.is_listening:
            return
        
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        
        if config.DEBUG_MODE:
            print("[Voice] Started listening")
    
    def stop_listening(self):
        """Stop voice recognition"""
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
        
        if config.DEBUG_MODE:
            print("[Voice] Stopped listening")
    
    def _listen_loop(self):
        """Background loop for continuous voice recognition"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Listen for audio
                    audio = self.recognizer.listen(
                        source,
                        timeout=config.VOICE_TIMEOUT,
                        phrase_time_limit=config.VOICE_PHRASE_TIME_LIMIT
                    )
                
                # Recognize speech
                command = self.recognizer.recognize_google(
                    audio,
                    language=config.VOICE_LANGUAGE
                )
                
                # Process command
                self._process_command(command.lower())
                
            except sr.WaitTimeoutError:
                # No speech detected, continue
                continue
            except sr.UnknownValueError:
                # Could not understand audio
                if config.DEBUG_MODE:
                    print("[Voice] Could not understand audio")
            except sr.RequestError as e:
                # API error
                if config.DEBUG_MODE:
                    print(f"[Voice] Recognition error: {e}")
            except Exception as e:
                if config.DEBUG_MODE:
                    print(f"[Voice] Unexpected error: {e}")
    
    def _process_command(self, command):
        """
        Process recognized voice command
        
        Args:
            command: Recognized command string (lowercase)
        """
        if not command:
            return
        
        self.last_command = command
        
        if config.DEBUG_MODE:
            print(f"[Voice] Command detected: {command}")
        
        # Check if cooldown allows processing
        if not self.mode_manager.can_perform_action('voice_command', config.VOICE_COMMAND_COOLDOWN):
            return
        
        # Handle search commands (work in all modes)
        if self._is_search_command(command):
            self._handle_search(command)
            return
        
        # Route to appropriate controller based on current mode
        current_mode = self.mode_manager.current_mode
        
        if current_mode == 'PPT' and self.ppt_callback:
            # Check if command is for PPT control
            if self._is_ppt_command(command):
                self.ppt_callback(command)
        
        # Add other mode-specific handlers here if needed
    
    def _is_search_command(self, command):
        """Check if command is a search request"""
        search_keywords = config.VOICE_COMMANDS.get('search', [])
        return any(keyword in command for keyword in search_keywords)
    
    def _is_ppt_command(self, command):
        """Check if command is for PPT control"""
        for action, keywords in config.VOICE_COMMANDS.items():
            if action in ['next', 'previous']:
                if any(keyword in command for keyword in keywords):
                    return True
        return False
    
    def _handle_search(self, command):
        """
        Handle search command - open browser with query
        
        Args:
            command: Voice command containing search query
        """
        # Extract search query
        search_keywords = config.VOICE_COMMANDS.get('search', [])
        query = command
        
        # Remove search trigger words from query
        for keyword in search_keywords:
            query = query.replace(keyword, '').strip()
        
        if query:
            # Open Google search
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            try:
                webbrowser.open(search_url)
                if config.DEBUG_MODE:
                    print(f"[Voice] Searching for: {query}")
            except Exception as e:
                if config.DEBUG_MODE:
                    print(f"[Voice] Search error: {e}")
    
    def get_last_command(self):
        """Get the last recognized command"""
        return self.last_command
    
    def cleanup(self):
        """Cleanup resources"""
        self.stop_listening()
