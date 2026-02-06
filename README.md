# Real-Time Object Detector

A powerful, easy-to-use real-time object detection system using YOLOv8. Supports webcam, video files, and images with both command-line and GUI interfaces.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange.svg)

## Features

✨ **Multiple Detection Modes**
- 🎥 Real-time webcam detection
- 📹 Video file processing
- 🖼️ Image detection

🎯 **Advanced Capabilities**
- Detects 80+ object classes (COCO dataset)
- Adjustable confidence threshold
- FPS counter and performance metrics
- Screenshot capture
- Video output saving

🖥️ **Two Interfaces**
- Command-line interface for automation
- GUI application for ease of use

## Installation

### Prerequisites
- Python 3.8 or higher
- Webcam (for real-time detection)
- GPU (optional, but recommended for better performance)

### Step 1: Clone or Extract the Project
```bash
cd realtime_object_detector
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

The first time you run the detector, it will automatically download the YOLOv8 model (about 6MB for the nano model).

## Quick Start

### GUI Application (Easiest)
```bash
python gui_app.py
```

1. Select a model (yolov8n.pt is fastest, yolov8x.pt is most accurate)
2. Adjust confidence threshold (0.5 is default)
3. Choose source (Webcam, Video File, or Image File)
4. Click "Start Detection"
5. Use "Save Screenshot" to capture results

### Command Line Interface

#### Webcam Detection
```bash
python detector.py --mode webcam
```

Press 'q' to quit, 's' to save screenshot

#### Video File Detection
```bash
python detector.py --mode video --source path/to/video.mp4 --output output.mp4
```

#### Image Detection
```bash
python detector.py --mode image --source path/to/image.jpg --output output.jpg
```

## Available Models

| Model | Size | Speed | Accuracy | Use Case |
|-------|------|-------|----------|----------|
| yolov8n.pt | 6MB | Fastest | Good | Real-time on CPU |
| yolov8s.pt | 22MB | Fast | Better | Balanced |
| yolov8m.pt | 52MB | Medium | Great | GPU recommended |
| yolov8l.pt | 87MB | Slow | Excellent | High accuracy |
| yolov8x.pt | 131MB | Slowest | Best | Maximum accuracy |

## Command Line Arguments

```bash
python detector.py [OPTIONS]

Options:
  --mode          Detection mode: webcam, video, or image (default: webcam)
  --source        Source: camera ID (0), or file path (default: 0)
  --output        Output path for saving results (optional)
  --model         YOLO model to use (default: yolov8n.pt)
  --conf          Confidence threshold 0-1 (default: 0.5)
```

### Examples

```bash
# Use different camera
python detector.py --mode webcam --source 1

# Process video with high confidence threshold
python detector.py --mode video --source input.mp4 --output output.mp4 --conf 0.7

# Use larger model for better accuracy
python detector.py --mode webcam --model yolov8m.pt

# Detect objects in image with low confidence to see more detections
python detector.py --mode image --source photo.jpg --output result.jpg --conf 0.3
```

## Detected Object Classes

The system can detect 80 different object classes from the COCO dataset, including:

**People & Animals:** person, cat, dog, horse, bird, etc.
**Vehicles:** car, truck, bus, bicycle, motorcycle, airplane, train, boat
**Indoor Objects:** chair, couch, bed, dining table, tv, laptop, keyboard, mouse
**Kitchen Items:** bottle, cup, fork, knife, spoon, bowl, banana, apple, sandwich
**Sports:** baseball bat, tennis racket, frisbee, skis, snowboard, sports ball
**And many more!**

## Performance Tips

### For Better FPS:
1. Use smaller model (yolov8n.pt)
2. Reduce input resolution
3. Increase confidence threshold (fewer detections to draw)
4. Use GPU if available

### For Better Accuracy:
1. Use larger model (yolov8m.pt or yolov8l.pt)
2. Lower confidence threshold
3. Ensure good lighting
4. Position camera closer to objects

## Keyboard Shortcuts

**Webcam Mode:**
- `q` - Quit detection
- `s` - Save screenshot

**GUI Application:**
- Use buttons for all controls

## Troubleshooting

### Camera Not Working
```bash
# Test camera access
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera Error')"
```

### Low FPS
- Try a smaller model (yolov8n.pt)
- Close other applications
- Check if GPU is being used (CUDA)

### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Model Download Issues
The model will download automatically on first run. If it fails:
```bash
# Manually download
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

## Project Structure

```
realtime_object_detector/
├── detector.py          # Command-line interface
├── gui_app.py          # GUI application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── examples/          # Example images/videos (add your own)
```

## Advanced Usage

### Custom Training
To detect custom objects, you can train YOLOv8 on your own dataset:

```python
from ultralytics import YOLO

# Load a model
model = YOLO('yolov8n.pt')

# Train the model
model.train(data='custom_data.yaml', epochs=100)

# Use in detector
python detector.py --model runs/detect/train/weights/best.pt
```

### Batch Processing
```bash
# Process multiple images
for img in images/*.jpg; do
    python detector.py --mode image --source "$img" --output "results/$(basename $img)"
done
```

### Integration
```python
from detector import ObjectDetector

# Initialize
detector = ObjectDetector('yolov8n.pt', conf_threshold=0.5)

# Detect in image
result = detector.detect_image('image.jpg', output_path='output.jpg')
```

## System Requirements

**Minimum:**
- CPU: Dual-core 2.0 GHz
- RAM: 4GB
- Python 3.8+
- Webcam (for real-time detection)

**Recommended:**
- CPU: Quad-core 2.5 GHz or better
- RAM: 8GB+
- GPU: NVIDIA GPU with CUDA support
- Python 3.9+

## GPU Acceleration

For NVIDIA GPUs:
```bash
# Install CUDA-enabled PyTorch
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

Check GPU usage:
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
```

## Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit improvements
- Share your use cases

## License

This project uses:
- YOLOv8 (AGPL-3.0)
- OpenCV (Apache 2.0)
- Other open-source libraries

## Credits

- **YOLOv8**: Ultralytics (https://github.com/ultralytics/ultralytics)
- **COCO Dataset**: Common Objects in Context
- **OpenCV**: Open Source Computer Vision Library

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review Ultralytics YOLOv8 documentation
3. Check OpenCV documentation

## Version History

**v1.0.0** (Current)
- Initial release
- Webcam, video, and image detection
- GUI and CLI interfaces
- Multiple YOLO models support
- Screenshot and video saving

---

**Happy Detecting! 🎯**

Made with ❤️ using YOLOv8 and OpenCV
