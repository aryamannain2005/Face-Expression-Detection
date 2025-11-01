# Real-Time Face Expression Detection

A powerful real-time facial expression detection system built with Python, OpenCV, and FER (Facial Emotion Recognition). This project can detect and classify 7 different emotions in real-time using your webcam.

## 🎯 Features

- **Real-time emotion detection** with live webcam feed
- **7 emotion classifications**: Happy, Sad, Angry, Fear, Surprise, Disgust, Neutral
- **Confidence scoring** for each detected emotion
- **Visual emotion bars** showing confidence levels for all emotions
- **Emotion history tracking** with real-time graph
- **FPS counter** for performance monitoring
- **Frame capture** - save interesting moments with 's' key
- **Configurable parameters** via command line arguments
- **Robust error handling** and graceful cleanup

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Test Installation

```bash
python3 test_installation.py
```

### 3. Run the Application

Choose from three versions based on your needs:

#### **Stable Version** (Recommended for reliability)
```bash
python3 expression_detection_stable.py --camera 0
```

#### **Enhanced Version** (Recommended for performance)
```bash
python3 expression_detection_enhanced.py --camera 0
```

## 📋 Requirements

- Python 3.7+
- Webcam
- macOS/Linux/Windows

### Dependencies

- `opencv-python` - Computer vision and camera handling
- `fer` - Facial Emotion Recognition library
- `numpy` - Numerical computing
- `tensorflow` - Deep learning backend
- `mtcnn` - Face detection
- `Pillow` - Image processing
- `matplotlib` - Plotting (for future enhancements)
- `moviepy` - Video processing

## 🎮 Usage

### Basic Usage

```bash
# Enhanced version (recommended)
python3 expression_detection_enhanced.py --camera 0

# Stable version
python3 expression_detection_stable.py --camera 0
```

### Advanced Usage with Parameters

```bash
# Use different camera (if you have multiple cameras)
python3 expression_detection_enhanced.py --camera 1

# Adjust confidence threshold (0.0 to 1.0)
python3 expression_detection_enhanced.py --confidence 0.7

# Change emotion history size
python3 expression_detection_enhanced.py --history 50

# Adjust processing FPS (lower = less lag)
python3 expression_detection_enhanced.py --fps 10

# Combine multiple parameters
python3 expression_detection_enhanced.py --camera 0 --confidence 0.6 --history 40 --fps 12
```

### Controls

- **'q'** - Quit the application
- **'s'** - Save current frame as image

## 🆕 Version Differences

### **Stable Version Features** (`expression_detection_stable.py`)
- **Reliable performance** with no threading issues
- **High accuracy** emotion detection
- **Smooth performance** optimized for stability
- **All interactive controls** - toggle features on/off
- **Real-time statistics** and performance monitoring
- **Better error handling**

### **Enhanced Version Features** (`expression_detection_enhanced.py`)
- **Optimized performance** with frame skipping
- **Lower lag** through reduced processing
- **Temporal smoothing** for more stable results
- **Enhanced UI** with visual effects
- **Interactive controls** - toggle features on/off
- **Real-time statistics** and performance monitoring
- **Recording capability** with 'r' key
- **Adjustable confidence** with +/- keys
- **Better performance tracking**

### **Controls** (Both Versions)
- **Q** - Quit
- **S** - Save frame
- **R** - Toggle recording (Enhanced only)
- **B** - Toggle emotion bars
- **H** - Toggle history graph
- **F** - Toggle FPS display
- **+/-** - Adjust confidence threshold

## 🎨 Features Explained

### Emotion Detection
The system uses a pre-trained deep learning model to detect 7 different emotions:
- 😊 **Happy** - Joy, contentment, pleasure
- 😢 **Sad** - Sorrow, grief, melancholy
- 😠 **Angry** - Rage, irritation, frustration
- 😨 **Fear** - Anxiety, terror, apprehension
- 😲 **Surprise** - Astonishment, amazement, shock
- 🤢 **Disgust** - Aversion, repulsion, distaste
- 😐 **Neutral** - No particular emotion

### Visual Elements

1. **Face Rectangle**: Color-coded box around detected faces
2. **Emotion Label**: Shows dominant emotion with confidence percentage and emoji
3. **Emotion Bars**: Animated confidence bars for all emotions
4. **History Graph**: Real-time animated graph showing emotion changes
5. **FPS Counter**: Performance indicator with processing metrics
6. **Interactive Controls**: On-screen help and status information

### Color Coding
- **Red** - Angry
- **Orange** - Disgust
- **Purple** - Fear
- **Yellow** - Happy
- **Blue** - Sad
- **Green** - Surprise
- **White** - Neutral

## 🔧 Configuration

### Command Line Arguments

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--camera` | int | 0 | Camera device index |
| `--confidence` | float | 0.35/0.4 | Minimum confidence threshold (0.0-1.0) |
| `--history` | int | 60 | Number of frames to keep in emotion history |
| `--fps` | int | 15 | Target processing FPS (Enhanced only) |
| `--no-smoothing` | flag | False | Disable temporal smoothing (Enhanced only) |

### Performance Tips

1. **Good lighting**: Ensure your face is well-lit for better detection
2. **Face positioning**: Keep your face clearly visible to the camera
3. **Distance**: Maintain a reasonable distance (1-3 feet) from the camera
4. **Background**: Use a simple, uncluttered background
5. **Confidence threshold**: Adjust based on your needs:
   - Lower (0.3-0.5): More sensitive, may detect emotions more frequently
   - Higher (0.7-0.9): More conservative, only shows high-confidence detections
6. **Version selection**:
   - **Stable**: Best for reliability and accuracy
   - **Enhanced**: Best balance of features and performance, optimized for smooth display

## 🐛 Troubleshooting

### Common Issues

1. **Camera not found**
   ```bash
   # First, find your camera index
   python3 quick_camera_test.py
   
   # Then use the working camera index
   python3 expression_detection_enhanced.py --camera 0
   python3 expression_detection_enhanced.py --camera 1
   ```

2. **Poor performance**
   - Close other applications using the camera
   - Reduce resolution in the code if needed
   - Ensure good lighting conditions
   - Try the Ultra version for maximum performance

3. **FER installation issues**
   ```bash
   # Reinstall FER
   pip uninstall fer
   pip install fer
   ```

4. **OpenCV issues**
   ```bash
   # Reinstall OpenCV
   pip uninstall opencv-python
   pip install opencv-python
   ```

### System Requirements

- **macOS**: Built-in camera or external webcam
- **Linux**: USB webcam or built-in camera
- **Windows**: Any compatible webcam

## 📁 Project Structure

```
├── expression_detection_stable.py       # Stable version (reliable)
├── expression_detection_enhanced.py      # Enhanced version (performance optimized)
├── test_installation.py                  # Installation test script
├── quick_camera_test.py                 # Quick camera detection tool
├── find_camera.py                        # Detailed camera detection tool
├── demo.py                              # Demo script
├── requirements.txt                     # Python dependencies
├── README.md                            # This file
├── LICENSE                              # MIT License
└── .gitignore                          # Git ignore file
```

## 🔮 Future Enhancements

- [ ] Emotion statistics and analytics
- [ ] Recording and playback functionality
- [ ] Multiple face detection and tracking
- [ ] Emotion-based triggers and actions
- [ ] Web interface for remote monitoring
- [ ] Integration with other applications
- [ ] Custom emotion training
- [ ] Real-time emotion classification accuracy improvements
- [ ] Support for more emotion categories
- [ ] Cross-platform mobile app

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Submitting pull requests
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [FER (Facial Emotion Recognition)](https://github.com/justinshenk/fer) - The core emotion detection library
- [OpenCV](https://opencv.org/) - Computer vision library
- [MTCNN](https://github.com/ipazc/mtcnn) - Face detection algorithm

---

**Happy coding! 😊** 