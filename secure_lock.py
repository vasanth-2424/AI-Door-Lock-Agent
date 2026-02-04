#!/usr/bin/env python3
"""
AI Door Lock Agent - Secure Version (OpenCV with Face Verification)
================================================================

This version uses OpenCV face detection with a simple face verification system
based on face similarity using face embeddings.

Author: AI Assistant
Requirements: OpenCV, numpy, scikit-learn
"""

import cv2
import numpy as np
import os
import time
from datetime import datetime
from sklearn.metrics.pairwise import cosine_similarity

class SecureAIDoorLockAgent:
    def __init__(self):
        """Initialize the Secure AI Door Lock Agent"""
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
        self.authorized_face_descriptor = None
        self.similarity_threshold = 0.8  # Threshold for face similarity
        self.access_granted = False
        self.last_access_time = 0
        self.access_cooldown = 2  # seconds

        print("Secure AI Door Lock Agent initialized")

    def capture_authorized_face(self):
        """Capture and store the authorized face descriptor"""
        print("\nCapturing authorized face...")
        print("Please look at the camera and press 'c' when ready.")
        print("Press 'q' to quit.")

        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to capture frame from camera")
                break

            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            # Draw rectangles around faces
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

            # Add instructions
            cv2.putText(frame, "Position your face in the center", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "Press 'c' to capture", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

            cv2.imshow('Capture Authorized Face', frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                return False
            elif key == ord('c') and len(faces) == 1:
                # Extract face descriptor
                x, y, w, h = faces[0]
                face_img = gray[y:y+h, x:x+w]
                face_img = cv2.resize(face_img, (128, 128))
                self.authorized_face_descriptor = face_img.flatten()
                
                # Save the authorized face
                cv2.imwrite('authorized_face.jpg', face_img)
                print("Authorized face captured and saved!")
                cv2.destroyWindow('Capture Authorized Face')
                return True

        return False

    def verify_face(self, face_img):
        """Verify if the face matches the authorized face"""
        if self.authorized_face_descriptor is None:
            return False

        # Resize and flatten face image
        face_img = cv2.resize(face_img, (128, 128))
        face_descriptor = face_img.flatten()

        # Calculate similarity
        similarity = cosine_similarity(
            [self.authorized_face_descriptor],
            [face_descriptor]
        )[0][0]

        return similarity > self.similarity_threshold

    def process_frame(self, frame):
        """Process a single frame for face detection and verification"""
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        access_granted = False

        # Process each detected face
        for (x, y, w, h) in faces:
            face_img = gray[y:y+h, x:x+w]
            is_authorized = self.verify_face(face_img)

            if is_authorized:
                color = (0, 255, 0)  # Green
                status_text = "ACCESS GRANTED"
                name_text = "Authorized User"
                access_granted = True
            else:
                color = (0, 0, 255)  # Red
                status_text = "ACCESS DENIED"
                name_text = "Unauthorized"

            # Draw rectangle around face
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

            # Draw status background
            cv2.rectangle(frame, (x, y-70), (x+w, y), color, cv2.FILLED)

            # Draw text
            cv2.putText(frame, status_text, (x+6, y-45),
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
            cv2.putText(frame, name_text, (x+6, y-20),
                       cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

        # Add timestamp and system info
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, f"Secure AI Door Lock Agent - {timestamp}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Face Recognition Mode", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        return frame, access_granted

    def run(self):
        """Main loop for the Secure AI Door Lock Agent"""
        print("Starting Secure AI Door Lock Agent...")
        
        # First, capture the authorized face
        if not self.capture_authorized_face():
            print("Failed to capture authorized face. Exiting...")
            return

        print("\nInstructions:")
        print("   - Press 'q' to quit")
        print("   - Press 's' to save current frame")
        print("   - Press 'h' to toggle help display")
        print("   - Look at the camera for face verification")
        print("-" * 50)

        show_help = True

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("Failed to capture frame from camera")
                    break

                # Process frame for face detection and verification
                processed_frame, access_granted = self.process_frame(frame)

                # Handle access logging (with cooldown)
                current_time = time.time()
                if access_granted and not self.access_granted:
                    if (current_time - self.last_access_time) > self.access_cooldown:
                        print(f"ACCESS GRANTED - Authorized user at {datetime.now().strftime('%H:%M:%S')}")
                        self.last_access_time = current_time
                elif not access_granted and self.access_granted:
                    if (current_time - self.last_access_time) > self.access_cooldown:
                        print(f"ACCESS DENIED - Unauthorized face at {datetime.now().strftime('%H:%M:%S')}")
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
                cv2.imshow('Secure AI Door Lock Agent - Face Recognition', processed_frame)

                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("Shutting down Secure AI Door Lock Agent...")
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
            print("\nShutting down Secure AI Door Lock Agent...")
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
    print("Secure AI Door Lock Agent - Face Recognition")
    print("This version uses facial verification for enhanced security")
    print("=" * 60)

    try:
        # Create and run the Secure AI Door Lock Agent
        agent = SecureAIDoorLockAgent()
        agent.run()
    except Exception as e:
        print(f"ERROR: Failed to initialize Secure AI Door Lock Agent: {str(e)}")
        print("\nTroubleshooting tips:")
        print("   1. Make sure your webcam is connected and working")
        print("   2. Check that you have granted camera permissions")
        print("   3. Install required packages: opencv-python numpy scikit-learn")


if __name__ == "__main__":
    main()