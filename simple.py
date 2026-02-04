#!/usr/bin/env python3
"""
AI Door Lock Agent - Simple Version (OpenCV Only)
================================================

A simplified version that uses only OpenCV for face detection.
This version doesn't require face_recognition or dlib, making it easier to install.

Author: AI Assistant
Requirements: OpenCV, numpy
"""

import cv2
import numpy as np
import os
import time
from datetime import datetime
import argparse


class SimpleAIDoorLockAgent:
    def __init__(self):
        """Initialize the Simple AI Door Lock Agent"""
        # Initialize webcam
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam. Please check your camera connection.")

        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        # Load OpenCV face cascade
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

        if self.face_cascade.empty():
            raise RuntimeError("Could not load face cascade classifier")

        # Access control settings
        self.access_granted = False
        self.face_detected = False
        self.last_access_time = 0
        self.access_cooldown = 2  # seconds

        print("Simple AI Door Lock Agent initialized")
        print("Using OpenCV face detection (no face recognition)")
        print("All detected faces will be granted access")
        print("=" * 50)

    def process_frame(self, frame):
        """
        Process a single frame for face detection

        Args:
            frame: OpenCV frame from webcam

        Returns:
            tuple: (processed_frame, access_granted)
        """
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        access_granted = len(faces) > 0

        # Draw rectangles around faces and add status
        for (x, y, w, h) in faces:
            if access_granted:
                color = (0, 255, 0)  # Green
                status_text = "ACCESS GRANTED"
                name_text = "Face Detected"
            else:
                color = (0, 0, 255)  # Red
                status_text = "ACCESS DENIED"
                name_text = "No Face Detected"

            # Draw rectangle around face
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

            # Draw status background
            cv2.rectangle(frame, (x, y - 70), (x + w, y), color, cv2.FILLED)

            # Draw text
            cv2.putText(frame, status_text, (x + 6, y - 45),
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
            cv2.putText(frame, name_text, (x + 6, y - 20),
                       cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

        # Add timestamp and system info
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, f"Simple AI Door Lock Agent - {timestamp}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Face Detection Mode", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Faces Detected: {len(faces)}", (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        return frame, access_granted

    def run(self):
        """Main loop for the Simple AI Door Lock Agent"""
        print("Starting Simple AI Door Lock Agent...")
        print("Instructions:")
        print("   - Press 'q' to quit")
        print("   - Press 's' to save current frame")
        print("   - Press 'h' to toggle help display")
        print("   - Look at the camera for face detection")
        print("-" * 50)

        show_help = True

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("Failed to capture frame from camera")
                    break

                # Process frame for face detection
                processed_frame, access_granted = self.process_frame(frame)

                # Handle access logging (with cooldown to prevent spam)
                current_time = time.time()
                if access_granted and not self.access_granted:
                    if (current_time - self.last_access_time) > self.access_cooldown:
                        print(f"ACCESS GRANTED - Face detected at {datetime.now().strftime('%H:%M:%S')}")
                        self.last_access_time = current_time
                elif not access_granted and self.access_granted:
                    if (current_time - self.last_access_time) > self.access_cooldown:
                        print(f"ACCESS DENIED - No face detected at {datetime.now().strftime('%H:%M:%S')}")
                        self.last_access_time = current_time

                self.access_granted = access_granted

                # Add help text if enabled
                if show_help:
                    help_text = [
                        "Controls:",
                        "Q - Quit",
                        "S - Save frame",
                        "H - Toggle help"
                    ]
                    y_offset = 120
                    for text in help_text:
                        cv2.putText(processed_frame, text, (10, y_offset),
                                 cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
                        y_offset += 20

                # Display the frame
                cv2.imshow('Simple AI Door Lock Agent - Face Detection', processed_frame)

                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("Shutting down Simple AI Door Lock Agent...")
                    break
                elif key == ord('s'):
                    # Save current frame
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"captured_frame_{timestamp}.jpg"
                    cv2.imwrite(filename, processed_frame)
                    print(f"Frame saved as: {filename}")
                elif key == ord('h'):
                    show_help = not show_help
                    print(f"Help display: {'ON' if show_help else 'OFF'}")

        except KeyboardInterrupt:
            print("\nShutting down Simple AI Door Lock Agent...")
        except Exception as e:
            print(f"ERROR: Error during execution: {str(e)}")
        finally:
            self.cleanup()

    def cleanup(self):
        """Clean up resources"""
        if hasattr(self, 'cap'):
            self.cap.release()
        cv2.destroyAllWindows()
        print("Cleanup completed")


def main():
    """Main function"""
    print("Simple AI Door Lock Agent - Face Detection Only")
    print("This version uses only OpenCV and doesn't require face_recognition")
    print("=" * 60)

    try:
        # Create and run the Simple AI Door Lock Agent
        agent = SimpleAIDoorLockAgent()
        agent.run()
    except Exception as e:
        print(f"ERROR: Failed to initialize Simple AI Door Lock Agent: {str(e)}")
        print("\nTroubleshooting tips:")
        print("   1. Make sure your webcam is connected and working")
        print("   2. Install OpenCV: pip install opencv-python")
        print("   3. Try running: python -c 'import cv2; print(cv2.__version__)'")


if __name__ == "__main__":
    main()






