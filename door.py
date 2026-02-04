#!/usr/bin/env python3
"""
AI Door Lock Agent - Facial Recognition Access Control
=====================================================

An intelligent door lock system that uses facial recognition to control access.
Loads known faces, captures live video, and grants/denies access based on face matching.

Author: AI Assistant
Requirements: OpenCV, face_recognition, numpy, PIL
"""

import cv2
import face_recognition
import numpy as np
import os
import time
from datetime import datetime
import argparse


class AIDoorLockAgent:
    def __init__(self, known_faces_dir="known_faces", tolerance=0.6):
        """
        Initialize the AI Door Lock Agent

        Args:
            known_faces_dir (str): Directory containing known face images
            tolerance (float): Face matching tolerance (lower = stricter)
        """
        self.known_faces_dir = known_faces_dir
        self.tolerance = tolerance
        self.known_face_encodings = []
        self.known_face_names = []
        self.load_known_faces()

        # Initialize webcam
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam. Please check your camera connection.")

        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        print(f"AI Door Lock Agent initialized")
        print(f"Loaded {len(self.known_face_names)} known faces")
        print(f"Camera ready for facial recognition")
        print("=" * 50)

    def load_known_faces(self):
        """Load and encode all known faces from the specified directory"""
        if not os.path.exists(self.known_faces_dir):
            print(f"WARNING: Directory '{self.known_faces_dir}' not found. Creating it...")
            os.makedirs(self.known_faces_dir)
            return

        supported_formats = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
        image_files = [f for f in os.listdir(self.known_faces_dir)
                      if f.lower().endswith(supported_formats)]

        if not image_files:
            print(f"WARNING: No image files found in '{self.known_faces_dir}'")
            print("   Supported formats: JPG, JPEG, PNG, BMP, TIFF")
            return

        print(f"Loading {len(image_files)} known face(s)...")

        for image_file in image_files:
            image_path = os.path.join(self.known_faces_dir, image_file)
            try:
                # Load image and encode face
                face_image = face_recognition.load_image_file(image_path)
                face_encodings = face_recognition.face_encodings(face_image)

                if face_encodings:
                    # Use the first face found in the image
                    face_encoding = face_encodings[0]
                    self.known_face_encodings.append(face_encoding)

                    # Extract name from filename (remove extension)
                    name = os.path.splitext(image_file)[0]
                    self.known_face_names.append(name)

                    print(f"SUCCESS: Loaded face: {name}")
                else:
                    print(f"ERROR: No face found in: {image_file}")

            except Exception as e:
                print(f"ERROR: Error loading {image_file}: {str(e)}")

    def process_frame(self, frame):
        """
        Process a single frame for face detection and recognition

        Args:
            frame: OpenCV frame from webcam

        Returns:
            tuple: (processed_frame, access_granted, recognized_name)
        """
        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Find face locations and encodings
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        access_granted = False
        recognized_name = "Unknown"

        for face_encoding in face_encodings:
            # Compare with known faces
            matches = face_recognition.compare_faces(
                self.known_face_encodings, face_encoding, tolerance=self.tolerance
            )
            face_distances = face_recognition.face_distance(
                self.known_face_encodings, face_encoding
            )

            if True in matches:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    access_granted = True
                    recognized_name = self.known_face_names[best_match_index]

        # Draw rectangles and labels on faces
        for (top, right, bottom, left) in face_locations:
            # Scale back up face locations
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            # Choose color based on access status
            if access_granted:
                color = (0, 255, 0)  # Green
                status_text = "ACCESS GRANTED"
                name_text = f"Welcome, {recognized_name}!"
            else:
                color = (0, 0, 255)  # Red
                status_text = "ACCESS DENIED"
                name_text = "Unknown Person"

            # Draw rectangle around face
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

            # Draw status background
            cv2.rectangle(frame, (left, bottom - 70), (right, bottom), color, cv2.FILLED)

            # Draw text
            cv2.putText(frame, status_text, (left + 6, bottom - 45),
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
            cv2.putText(frame, name_text, (left + 6, bottom - 20),
                       cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

        # Add timestamp and system info
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, f"AI Door Lock Agent - {timestamp}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Known Faces: {len(self.known_face_names)}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        return frame, access_granted, recognized_name

    def run(self):
        """Main loop for the AI Door Lock Agent"""
        print("Starting AI Door Lock Agent...")
        print("Instructions:")
        print("   - Press 'q' to quit")
        print("   - Press 's' to save current frame")
        print("   - Press 'r' to reload known faces")
        print("   - Look at the camera for face detection")
        print("-" * 50)

        last_access_time = 0
        access_cooldown = 2  # seconds

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Failed to capture frame from camera")
                    break

                # Process frame for face recognition
                processed_frame, access_granted, recognized_name = self.process_frame(frame)

                # Handle access logging (with cooldown to prevent spam)
                current_time = time.time()
                if access_granted and (current_time - last_access_time) > access_cooldown:
                    print(f"ACCESS GRANTED - {recognized_name} at {datetime.now().strftime('%H:%M:%S')}")
                    last_access_time = current_time
                elif not access_granted and len(face_recognition.face_locations(cv2.resize(processed_frame, (0, 0), fx=0.25, fy=0.25))) > 0:
                    if (current_time - last_access_time) > access_cooldown:
                        print(f"ACCESS DENIED - Unknown person at {datetime.now().strftime('%H:%M:%S')}")
                        last_access_time = current_time

                # Display the frame
                cv2.imshow('AI Door Lock Agent - Facial Recognition', processed_frame)

                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("Shutting down AI Door Lock Agent...")
                    break
                elif key == ord('s'):
                    # Save current frame
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"captured_frame_{timestamp}.jpg"
                    cv2.imwrite(filename, processed_frame)
                    print(f"Frame saved as: {filename}")
                elif key == ord('r'):
                    # Reload known faces
                    print("Reloading known faces...")
                    self.known_face_encodings = []
                    self.known_face_names = []
                    self.load_known_faces()

        except KeyboardInterrupt:
            print("\nShutting down AI Door Lock Agent...")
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
    """Main function with command line argument parsing"""
    parser = argparse.ArgumentParser(description='AI Door Lock Agent - Facial Recognition Access Control')
    parser.add_argument('--faces-dir', default='known_faces',
                       help='Directory containing known face images (default: known_faces)')
    parser.add_argument('--tolerance', type=float, default=0.6,
                       help='Face matching tolerance 0.0-1.0 (default: 0.6, lower=stricter)')

    args = parser.parse_args()

    try:
        # Create and run the AI Door Lock Agent
        agent = AIDoorLockAgent(known_faces_dir=args.faces_dir, tolerance=args.tolerance)
        agent.run()
    except Exception as e:
        print(f"ERROR: Failed to initialize AI Door Lock Agent: {str(e)}")
        print("\nTroubleshooting tips:")
        print("   1. Make sure your webcam is connected and working")
        print("   2. Check that required libraries are installed (see requirements.txt)")
        print("   3. Ensure you have face images in the known_faces directory")
        print("   4. Try running: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
