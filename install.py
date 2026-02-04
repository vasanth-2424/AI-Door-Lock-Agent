#!/usr/bin/env python3
"""
Windows-specific installation script for AI Door Lock Agent
Handles dlib installation issues on Windows
"""

import subprocess
import sys
import os

def install_basic_packages():
    """Install basic packages that don't require compilation"""
    print("Installing basic packages...")
    basic_packages = [
        "opencv-python>=4.8.0.0",
        "numpy>=1.24.0",
        "Pillow>=10.0.0"
    ]

    for package in basic_packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"SUCCESS: {package} installed")
        except subprocess.CalledProcessError as e:
            print(f"ERROR: Failed to install {package}: {e}")
            return False
    return True

def install_dlib_windows():
    """Try different methods to install dlib on Windows"""
    print("\nInstalling dlib (this may take several minutes)...")

    # Method 1: Try installing pre-compiled wheel
    try:
        print("Attempting to install pre-compiled dlib wheel...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "dlib"])
        print("SUCCESS: dlib installed using pre-compiled wheel")
        return True
    except subprocess.CalledProcessError:
        print("Pre-compiled wheel not available, trying alternative methods...")

    # Method 2: Try installing with specific version
    try:
        print("Trying specific dlib version...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "dlib==19.22.0"])
        print("SUCCESS: dlib installed with specific version")
        return True
    except subprocess.CalledProcessError:
        print("Specific version installation failed...")

    # Method 3: Try installing from conda-forge (if conda is available)
    try:
        print("Trying conda installation...")
        subprocess.check_call(["conda", "install", "-c", "conda-forge", "dlib", "-y"])
        print("SUCCESS: dlib installed via conda")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Conda not available or installation failed...")

    print("ERROR: Could not install dlib using any method")
    print("\nManual installation required:")
    print("1. Install Visual Studio Build Tools from Microsoft")
    print("2. Or use Anaconda/Miniconda and run:")
    print("   conda install -c conda-forge dlib")
    print("3. Or download pre-compiled wheel from:")
    print("   https://github.com/sachadee/Dlib/releases")
    return False

def install_face_recognition():
    """Install face-recognition package"""
    print("\nInstalling face-recognition...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "face-recognition"])
        print("SUCCESS: face-recognition installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install face-recognition: {e}")
        return False

def test_installation():
    """Test if the installation works"""
    print("\nTesting installation...")
    try:
        import cv2
        import numpy as np
        import face_recognition
        print("SUCCESS: All packages imported successfully!")
        return True
    except ImportError as e:
        print(f"ERROR: Import failed: {e}")
        return False

def main():
    """Main installation function"""
    print("AI Door Lock Agent - Windows Installation")
    print("=" * 50)

    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 7):
        print("ERROR: Python 3.7 or higher is required")
        print(f"   Current version: {python_version.major}.{python_version.minor}")
        return False

    print(f"SUCCESS: Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")

    # Check face image
    face_image = "WIN_20251015_21_46_58_Pro.jpg"
    if os.path.exists(face_image):
        print(f"SUCCESS: Found known face image: {face_image}")
    else:
        print(f"WARNING: Known face image not found: {face_image}")

    # Install packages step by step
    success = True

    # Step 1: Install basic packages
    if not install_basic_packages():
        success = False

    # Step 2: Install dlib (this is the tricky one)
    if not install_dlib_windows():
        success = False

    # Step 3: Install face-recognition
    if not install_face_recognition():
        success = False

    # Step 4: Test installation
    if success and not test_installation():
        success = False

    if success:
        print("\nSUCCESS: Installation completed successfully!")
        print("\nYou can now run the AI Door Lock Agent:")
        print("   python ai_door_lock_agent.py")
    else:
        print("\nERROR: Installation incomplete.")
        print("\nAlternative installation methods:")
        print("1. Use Anaconda/Miniconda:")
        print("   conda install -c conda-forge dlib face-recognition opencv")
        print("   pip install face-recognition")
        print("\n2. Use pre-compiled wheels:")
        print("   Download from: https://github.com/sachadee/Dlib/releases")
        print("\n3. Install Visual Studio Build Tools and try again")

    return success

if __name__ == "__main__":
    main()






