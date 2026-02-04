#!/usr/bin/env python3
"""
Setup script for AI Door Lock Agent
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing AI Door Lock Agent dependencies...")
    print("=" * 50)

    try:
        # Install requirements
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("SUCCESS: Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install dependencies: {e}")
        print("\nTroubleshooting tips:")
        print("   1. Make sure you have pip installed")
        print("   2. Try running: pip install --upgrade pip")
        print("   3. On Windows, you might need Visual Studio Build Tools for dlib")
        print("   4. Alternative: Use conda instead of pip for dlib")
        return False

def check_face_image():
    """Check if known face image exists"""
    face_image = "WIN_20251015_21_46_58_Pro.jpg"

    if os.path.exists(face_image):
        print(f"SUCCESS: Found known face image: {face_image}")
        return True
    else:
        print(f"WARNING: Known face image not found: {face_image}")
        print("   Please ensure your face image is in the current directory")
        return False

def main():
    """Main setup function"""
    print("AI Door Lock Agent - Setup")
    print("=" * 50)

    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 7):
        print("ERROR: Python 3.7 or higher is required")
        print(f"   Current version: {python_version.major}.{python_version.minor}")
        return False

    print(f"SUCCESS: Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")

    # Check face image
    face_ok = check_face_image()

    # Install dependencies
    deps_ok = install_requirements()

    if deps_ok and face_ok:
        print("\nSUCCESS: Setup completed successfully!")
        print("\nYou can now run the AI Door Lock Agent:")
        print("   python ai_door_lock_agent.py")
        return True
    else:
        print("\nERROR: Setup incomplete. Please resolve the issues above.")
        return False

if __name__ == "__main__":
    main()
