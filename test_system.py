"""
Quick System Test Script
Run this to verify all components work
"""

import sys

def test_imports():
    """Test all required imports"""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    tests = [
        ('OpenCV', 'cv2'),
        ('MediaPipe', 'mediapipe'),
        ('PyAutoGUI', 'pyautogui'),
        ('Speech Recognition', 'speech_recognition'),
        ('NumPy', 'numpy'),
        ('Pillow', 'PIL'),
    ]
    
    passed = 0
    failed = 0
    
    for name, module in tests:
        try:
            __import__(module)
            print(f"✅ {name:20s} OK")
            passed += 1
        except ImportError as e:
            print(f"❌ {name:20s} FAILED: {e}")
            failed += 1
    
    print(f"\nResult: {passed} passed, {failed} failed")
    return failed == 0


def test_camera():
    """Test camera access"""
    print("\n" + "="*60)
    print("TESTING CAMERA")
    print("="*60)
    
    try:
        import cv2
        camera = cv2.VideoCapture(0)
        
        if camera.isOpened():
            ret, frame = camera.read()
            if ret:
                print(f"✅ Camera working - Frame size: {frame.shape}")
                camera.release()
                return True
            else:
                print("❌ Camera opened but can't read frame")
                camera.release()
                return False
        else:
            print("❌ Cannot open camera")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False


def test_mediapipe():
    """Test MediaPipe hand detection"""
    print("\n" + "="*60)
    print("TESTING MEDIAPIPE")
    print("="*60)
    
    try:
        import mediapipe as mp
        mp_hands = mp.solutions.hands
        hands = mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        hands.close()
        print("✅ MediaPipe hand tracking OK")
        return True
    except Exception as e:
        print(f"❌ MediaPipe test failed: {e}")
        return False


def test_voice():
    """Test voice recognition"""
    print("\n" + "="*60)
    print("TESTING VOICE RECOGNITION")
    print("="*60)
    
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        microphones = sr.Microphone.list_microphone_names()
        
        if microphones:
            print(f"✅ Found {len(microphones)} microphone(s)")
            print(f"   Default: {microphones[0]}")
            return True
        else:
            print("❌ No microphones found")
            return False
    except Exception as e:
        print(f"❌ Voice test failed: {e}")
        return False


def test_project_files():
    """Test if all project files exist"""
    print("\n" + "="*60)
    print("TESTING PROJECT FILES")
    print("="*60)
    
    import os
    
    required_files = [
        'main.py',
        'config.py',
        'gesture_detector.py',
        'mode_manager.py',
        'voice_handler.py',
        'ui_overlay.py',
        'requirements.txt',
        'controllers/ppt_controller.py',
        'controllers/mouse_controller.py',
        'utils/logger.py',
        'utils/calibration.py',
    ]
    
    passed = 0
    failed = 0
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
            passed += 1
        else:
            print(f"❌ {file} - MISSING")
            failed += 1
    
    print(f"\nResult: {passed} passed, {failed} failed")
    return failed == 0


def test_config():
    """Test config file"""
    print("\n" + "="*60)
    print("TESTING CONFIGURATION")
    print("="*60)
    
    try:
        import config
        
        checks = [
            ('CAMERA_ID', config.CAMERA_ID),
            ('GESTURES', len(config.GESTURES)),
            ('MODES', len(config.MODES)),
            ('VOICE_ENABLED', config.VOICE_ENABLED),
        ]
        
        for name, value in checks:
            print(f"✅ {name:20s} = {value}")
        
        return True
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("GESTURE CONTROL SYSTEM - SYSTEM TEST")
    print("="*60)
    
    results = {
        'Imports': test_imports(),
        'Camera': test_camera(),
        'MediaPipe': test_mediapipe(),
        'Voice': test_voice(),
        'Project Files': test_project_files(),
        'Configuration': test_config(),
    }
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20s} {status}")
    
    total = len(results)
    passed = sum(results.values())
    
    print("\n" + "="*60)
    print(f"TOTAL: {passed}/{total} tests passed")
    print("="*60)
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready to use.")
        print("   Run: python main.py")
        return 0
    else:
        print("\n⚠️  Some tests failed. Fix issues before running main.py")
        print("   See QUICKSTART.md for troubleshooting")
        return 1


if __name__ == "__main__":
    sys.exit(main())
