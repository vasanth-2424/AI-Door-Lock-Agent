# Quick Start Guide - Windows

## 🚀 Fastest Way to Get Started

### Step 1: Install Basic Dependencies
```bash
pip install opencv-python numpy Pillow
```

### Step 2: Run Simple Version (Recommended for First Time)
```bash
python ai_door_lock_simple.py
```

This version:
- ✅ Works immediately (no complex dependencies)
- ✅ Detects faces in real-time
- ✅ Shows "ACCESS GRANTED" when faces are detected
- ✅ Shows "ACCESS DENIED" when no faces are detected
- ✅ Uses your webcam
- ✅ Has the same visual interface as the full version

### Step 3: Upgrade to Full Version (Optional)

If you want actual facial recognition (matching against known faces):

1. **Try the Windows installer:**
   ```bash
   python install_windows.py
   ```

2. **If that fails, try manual installation:**
   ```bash
   # Install Visual Studio Build Tools first, then:
   pip install dlib face-recognition
   ```

3. **Run the full version:**
   ```bash
   python ai_door_lock_agent.py
   ```

## 🎮 Controls

Both versions support the same controls:
- **Q** - Quit the application
- **S** - Save current frame as image
- **H** - Toggle help display (simple version only)
- **R** - Reload known faces (full version only)

## 🔧 Troubleshooting

### "Could not open webcam"
- Check if your camera is connected
- Make sure no other application is using the camera
- Try running as administrator

### "Module not found" errors
- Make sure you're in the correct directory
- Try: `python -m pip install opencv-python`

### Installation issues with face_recognition
- Use the simple version instead
- Or install Anaconda/Miniconda and use: `conda install -c conda-forge dlib`

## 📁 File Structure

```
known_faces/
├── ai_door_lock_agent.py      # Full version (with face recognition)
├── ai_door_lock_simple.py     # Simple version (face detection only)
├── install_windows.py         # Windows installation helper
├── setup.py                   # General setup script
├── requirements.txt           # Dependencies list
└── WIN_20251015_21_46_58_Pro.jpg  # Your known face image
```

## 🎯 What You'll See

Both versions will open a window showing:
- Live video from your webcam
- Green rectangles around detected faces
- "ACCESS GRANTED" or "ACCESS DENIED" text
- Timestamp and system information

The difference:
- **Simple version**: Any face = ACCESS GRANTED
- **Full version**: Only faces matching known images = ACCESS GRANTED

## ✅ Success Indicators

You'll know it's working when:
1. A window opens showing your webcam feed
2. Green rectangles appear around faces
3. Console shows "ACCESS GRANTED" messages
4. You can press 'Q' to quit

---

**Start with the simple version - it's guaranteed to work! 🎉**






