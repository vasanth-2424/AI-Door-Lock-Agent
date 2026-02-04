 🧠 AI Door Lock Agent - Facial Recognition Access Control

An intelligent door lock system that uses facial recognition to control access. The system loads known faces, captures live video using a webcam, and grants or denies access based on face matching.

![AI Door Lock Agent](https://img.shields.io/badge/AI-Door%20Lock%20Agent-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-red)
![Face Recognition](https://img.shields.io/badge/Face%20Recognition-1.3+-orange)

## 🎯 Features

- **Real-time Face Detection**: Uses webcam for live video processing
- **Facial Recognition**: Compares faces with known identities
- **Access Control**: Grants/denies access with clear visual feedback
- **Multiple Known Faces**: Support for multiple authorized users
- **Live Logging**: Real-time access attempts logging
- **Interactive Controls**: Keyboard shortcuts for system control
- **Configurable Tolerance**: Adjustable face matching sensitivity

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Webcam/Camera
- Windows/Linux/macOS

### Installation

#### Option 1: Full Installation (with Face Recognition)

1. **Clone or download this repository**
   ```bash
   git clone <your-repo-url>
   cd ai-door-lock-agent
   ```

2. **Windows Users - Use the Windows installer:**
   ```bash
   python install_windows.py
   ```

3. **Linux/Mac Users - Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   **Note**: On Windows, `dlib` and `face-recognition` may require Visual Studio Build Tools. Use the Windows installer script above for easier installation.

4. **Add known faces**
   - Place face images in the `known_faces` directory
   - Supported formats: JPG, JPEG, PNG, BMP, TIFF
   - Name files descriptively (e.g., `john_doe.jpg`, `jane_smith.png`)
   - Each image should contain one clear face

5. **Run the full system**
   ```bash
   python ai_door_lock_agent.py
   ```

#### Option 2: Simple Installation (OpenCV Only)

If you encounter installation issues with `face-recognition` or `dlib`, use the simplified version:

1. **Install basic dependencies:**
   ```bash
   pip install opencv-python numpy Pillow
   ```

2. **Run the simple version:**
   ```bash
   python ai_door_lock_simple.py
   ```

   This version detects faces but doesn't perform facial recognition (all faces are granted access).

## 🎮 Usage

### Basic Usage
```bash
python ai_door_lock_agent.py
```

### Advanced Usage
```bash
# Specify custom known faces directory
python ai_door_lock_agent.py --faces-dir /path/to/your/faces

# Adjust face matching tolerance (lower = stricter matching)
python ai_door_lock_agent.py --tolerance 0.5
```

### Interactive Controls

While the system is running:
- **'q'**: Quit the application
- **'s'**: Save current frame as image
- **'r'**: Reload known faces from directory

## 📁 Project Structure

```
ai-door-lock-agent/
├── ai_door_lock_agent.py    # Main application
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── known_faces/            # Directory for known face images
    ├── person1.jpg
    ├── person2.png
    └── ...
```

## ⚙️ Configuration

### Face Matching Tolerance

The `tolerance` parameter controls how strict the face matching is:
- **0.0**: Very strict (only exact matches)
- **0.4**: Strict (recommended for security)
- **0.6**: Moderate (default, balanced)
- **1.0**: Very lenient (may allow false positives)

### Known Faces Directory

By default, the system looks for face images in the `known_faces` directory. You can specify a different directory using the `--faces-dir` argument.

## 🔧 Troubleshooting

### Common Issues

1. **"Could not open webcam"**
   - Check if your camera is connected and not being used by another application
   - Try changing the camera index in the code (0, 1, 2, etc.)

2. **"No face found in image"**
   - Ensure images contain clear, front-facing faces
   - Good lighting and high resolution help
   - Avoid images with multiple faces or poor quality

3. **Installation issues with dlib**
   ```bash
   # On Windows, install Visual Studio Build Tools
   # Or use conda instead:
   conda install -c conda-forge dlib
   pip install face-recognition opencv-python
   ```

4. **Poor face recognition accuracy**
   - Add more diverse training images for each person
   - Ensure good lighting conditions
   - Adjust the tolerance parameter
   - Use high-quality, well-lit face images

### Performance Optimization

- **Frame Processing**: The system resizes frames for faster processing
- **Camera Resolution**: Adjust camera properties in the code if needed
- **Face Detection**: Uses HOG-based face detection for speed
- **Memory Usage**: Processes one frame at a time to minimize memory usage

## 🛡️ Security Considerations

- **Local Processing**: All face recognition happens locally (no cloud services)
- **Privacy**: Video data is not stored or transmitted
- **Access Logging**: Only access attempts are logged with timestamps
- **Physical Security**: Ensure the system is physically secure

## 🔮 Future Enhancements

- [ ] Database integration for user management
- [ ] Email/SMS notifications for access attempts
- [ ] Multi-camera support
- [ ] Face anti-spoofing detection
- [ ] Web interface for remote monitoring
- [ ] Integration with smart door locks
- [ ] Time-based access control
- [ ] Guest access management

## 📊 System Requirements

### Minimum Requirements
- Python 3.7+
- 4GB RAM
- USB Webcam (720p recommended)
- 1GB free disk space

### Recommended Requirements
- Python 3.9+
- 8GB RAM
- USB Webcam (1080p)
- SSD storage
- Good lighting conditions

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Review the console output for error messages
3. Ensure all dependencies are properly installed
4. Verify your camera is working with other applications

---

**Happy Coding! 🔐✨**
