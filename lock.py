#!/usr/bin/env python3
"""
AI Door Lock Agent - Custom Version with OpenCV Face Recognition
===============================================================

A custom version that uses OpenCV's built-in face recognition capabilities.
This version can be trained with your specific face image and will only
grant access to that face while denying all others.

Author: AI Assistant
Requirements: OpenCV, numpy, Pillow
"""

import cv2
import numpy as np
import os
import time
from datetime import datetime
import pickle
import argparse


class CustomAIDoorLockAgent:
    def __init__(self, known_faces_dir="known_faces", model_file="face_model.yml"):
        """
        Initialize the Custom AI Door Lock Agent

        Args:
            known_faces_dir (str): Directory containing known face images
            model_file (str): File to save/load the trained face recognition model
        """
        self.known_faces_dir = known_faces_dir
        self.model_file = model_file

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

        # Initialize face recognizer
        self.face_recognizer = cv2.face.LBPHFaceRecognizer_create()
        self.known_face_labels = []
        self.known_face_names = []

        # Access control settings
        self.access_granted = False
        self.recognized_name = "Unknown"
        self.last_access_time = 0
        self.access_cooldown = 2  # seconds
        self.confidence_threshold = 80  # Lower = more strict

        # Load or train the face recognition model
        self.load_or_train_model()

        print("Custom AI Door Lock Agent initialized")
        print(f"Known faces: {len(self.known_face_names)}")
        print(f"Confidence threshold: {self.confidence_threshold}")
        print("Camera ready for facial recognition")
        print("=" * 50)

    def load_or_train_model(self):
        """Load existing model or train new one from known faces"""
        if os.path.exists(self.model_file):
            try:
                self.face_recognizer.read(self.model_file)
                self.load_face_labels()
                print(f"SUCCESS: Loaded existing face model with {len(self.known_face_names)} faces")
                return
            except Exception as e:
                print(f"WARNING: Could not load existing model: {e}")

        # Train new model
        self.train_model()

    def train_model(self):
        """Train the face recognition model with known faces"""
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

        print(f"Training face recognition model with {len(image_files)} image(s)...")

        faces = []
        labels = []
        face_id = 0

        for image_file in image_files:
            image_path = os.path.join(self.known_faces_dir, image_file)
            try:
                # Load image
                img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    print(f"ERROR: Could not load image: {image_file}")
                    continue

                # Detect faces in the image
                detected_faces = self.face_cascade.detectMultiScale(img, 1.1, 4)

                if len(detected_faces) == 0:
                    print(f"ERROR: No face detected in: {image_file}")
                    continue
                elif len(detected_faces) > 1:
                    print(f"WARNING: Multiple faces detected in {image_file}, using the largest one")

                # Use the largest face (first one after sorting by area)
                detected_faces = sorted(detected_faces, key=lambda x: x[2]*x[3], reverse=True)
                x, y, w, h = detected_faces[0]

                # Extract face region
                face_img = img[y:y+h, x:x+w]
                faces.append(face_img)
                labels.append(face_id)

                # Extract name from filename
                name = os.path.splitext(image_file)[0]
                self.known_face_names.append(name)

                print(f"SUCCESS: Trained with face: {name}")
                face_id += 1

            except Exception as e:
                print(f"ERROR: Error processing {image_file}: {str(e)}")

        if len(faces) == 0:
            print("ERROR: No faces found for training")
            return

        # Train the recognizer
        try:
            self.face_recognizer.train(faces, np.array(labels))
            self.face_recognizer.save(self.model_file)
            self.save_face_labels()
            print(f"SUCCESS: Model trained and saved with {len(faces)} face(s)")
        except Exception as e:
            print(f"ERROR: Failed to train model: {str(e)}")

    def save_face_labels(self):
        """Save face labels to file"""
        try:
            with open("face_labels.pkl", "wb") as f:
                pickle.dump(self.known_face_names, f)
        except Exception as e:
            print(f"WARNING: Could not save face labels: {e}")

    def load_face_labels(self):
        """Load face labels from file"""
        try:
            with open("face_labels.pkl", "rb") as f:
                self.known_face_names = pickle.load(f)
        except Exception as e:
            print(f"WARNING: Could not load face labels: {e}")
            self.known_face_names = []

    def process_frame(self, frame):
        """
        Process a single frame for face detection and recognition

        Args:
            frame: OpenCV frame from webcam

        Returns:
            tuple: (processed_frame, access_granted, recognized_name)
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

        access_granted = False
        recognized_name = "Unknown"

        # Process each detected face
        for (x, y, w, h) in faces:
            # Extract face region for recognition
            face_img = gray[y:y+h, x:x+w]

            if len(self.known_face_names) > 0:
                # Try to recognize the face
                try:
                    label, confidence = self.face_recognizer.predict(face_img)

                    # Check if confidence is good enough
                    if confidence < self.confidence_threshold:
                        access_granted = True
                        if label < len(self.known_face_names):
                            recognized_name = self.known_face_names[label]
                        else:
                            recognized_name = "Known Face"
                    else:
                        access_granted = False
                        recognized_name = "Unknown Person"

                except Exception as e:
                    access_granted = False
                    recognized_name = "Recognition Error"
            else:
                # No trained faces, deny access
                access_granted = False
                recognized_name = "No Trained Faces"

            # Choose color based on access status
            if access_granted:
                color = (0, 255, 0)  # Green
                status_text = "ACCESS GRANTED"
                name_text = f"Welcome, {recognized_name}!"
            else:
                color = (0, 0, 255)  # Red
                status_text = "ACCESS DENIED"
                name_text = f"{recognized_name}"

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
        cv2.putText(frame, f"Custom AI Door Lock Agent - {timestamp}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Known Faces: {len(self.known_face_names)}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Confidence Threshold: {self.confidence_threshold}", (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        return frame, access_granted, recognized_name

    def run(self):
        """Main loop for the Custom AI Door Lock Agent"""
        print("Starting Custom AI Door Lock Agent...")
        print("Instructions:")
        print("   - Press 'q' to quit")
        print("   - Press 's' to save current frame")
        print("   - Press 'r' to retrain model")
        print("   - Press '+' to increase confidence threshold (stricter)")
        print("   - Press '-' to decrease confidence threshold (lenient)")
        print("   - Look at the camera for face recognition")
        print("-" * 50)

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("Failed to capture frame from camera")
                    break

                # Process frame for face recognition
                processed_frame, access_granted, recognized_name = self.process_frame(frame)

                # Handle access logging (with cooldown to prevent spam)
                current_time = time.time()
                if access_granted and (current_time - self.last_access_time) > self.access_cooldown:
                    print(f"ACCESS GRANTED - {recognized_name} at {datetime.now().strftime('%H:%M:%S')}")
                    self.last_access_time = current_time
                elif not access_granted and len(self.face_cascade.detectMultiScale(cv2.cvtColor(processed_frame, cv2.COLOR_BGR2GRAY))) > 0:
                    if (current_time - self.last_access_time) > self.access_cooldown:
                        print(f"ACCESS DENIED - {recognized_name} at {datetime.now().strftime('%H:%M:%S')}")
                        self.last_access_time = current_time

                # Display the frame
                cv2.imshow('Custom AI Door Lock Agent - Face Recognition', processed_frame)

                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("Shutting down Custom AI Door Lock Agent...")
                    break
                elif key == ord('s'):
                    # Save current frame
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"captured_frame_{timestamp}.jpg"
                    cv2.imwrite(filename, processed_frame)
                    print(f"Frame saved as: {filename}")
                elif key == ord('r'):
                    # Retrain model
                    print("Retraining face recognition model...")
                    self.train_model()
                elif key == ord('+') or key == ord('='):
                    # Increase confidence threshold (stricter)
                    self.confidence_threshold = min(100, self.confidence_threshold + 5)
                    print(f"Confidence threshold increased to: {self.confidence_threshold}")
                elif key == ord('-'):
                    # Decrease confidence threshold (more lenient)
                    self.confidence_threshold = max(10, self.confidence_threshold - 5)
                    print(f"Confidence threshold decreased to: {self.confidence_threshold}")

        except KeyboardInterrupt:
            print("\nShutting down Custom AI Door Lock Agent...")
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
    parser = argparse.ArgumentParser(description='Custom AI Door Lock Agent - OpenCV Face Recognition')
    parser.add_argument('--faces-dir', default='known_faces',
                       help='Directory containing known face images (default: known_faces)')
    parser.add_argument('--model-file', default='face_model.yml',
                       help='Face recognition model file (default: face_model.yml)')
    parser.add_argument('--confidence', type=int, default=80,
                       help='Confidence threshold for face recognition (default: 80, lower=stricter)')

    args = parser.parse_args()

    try:
        # Create and run the Custom AI Door Lock Agent
        agent = CustomAIDoorLockAgent(known_faces_dir=args.faces_dir, model_file=args.model_file)
        agent.confidence_threshold = args.confidence
        agent.run()
    except Exception as e:
        print(f"ERROR: Failed to initialize Custom AI Door Lock Agent: {str(e)}")
        print("\nTroubleshooting tips:")
        print("   1. Make sure your webcam is connected and working")
        print("   2. Check that OpenCV is installed: pip install opencv-python")
        print("   3. Ensure you have face images in the known_faces directory")
        print("   4. Make sure face images contain clear, single faces")


if __name__ == "__main__":
    main()
