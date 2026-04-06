#!/usr/bin/env python3
"""
Setup script for Gesture Control System
Automates installation and verification
"""

import subprocess
import sys
import os


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(text.center(60))
    print("=" * 60)


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✓ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed")
        print(f"Error: {e.stderr}")
        return False


def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 10:
        print("✓ Python version is compatible")
        return True
    else:
        print("✗ Python 3.10+ required")
        return False


def install_dependencies():
    """Install required packages"""
    print_header("INSTALLING DEPENDENCIES")
    
    # Upgrade pip first
    if not run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    ):
        return False
    
    # Install requirements
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing packages from requirements.txt"
    ):
        return False
    
    return True


def verify_installation():
    """Verify all dependencies are installed"""
    print_header("VERIFYING INSTALLATION")
    
    required_packages = [
        'cv2',
        'mediapipe',
        'pyautogui',
        'speech_recognition',
        'numpy'
    ]
    
    all_installed = True
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} installed")
        except ImportError:
            print(f"✗ {package} NOT installed")
            all_installed = False
    
    return all_installed


def create_directories():
    """Create necessary directories"""
    print_header("CREATING DIRECTORIES")
    
    directories = ['logs']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created {directory}/")
        else:
            print(f"✓ {directory}/ already exists")


def main():
    """Main setup process"""
    print_header("GESTURE CONTROL SYSTEM - SETUP")
    
    # Check Python version
    if not check_python_version():
        print("\nPlease install Python 3.10 or higher")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n✗ Installation failed!")
        print("Try installing packages manually:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    
    # Verify installation
    if not verify_installation():
        print("\n✗ Some packages failed to install")
        print("See errors above for details")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Success
    print_header("SETUP COMPLETE!")
    print("\nYour system is ready!")
    print("\nTo start the application:")
    print("  python main.py")
    print("\nFor help:")
    print("  See README.md")
    print()


if __name__ == "__main__":
    main()
