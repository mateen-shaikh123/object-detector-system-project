# Quick Start Guide

## Installation (2 minutes)

### Windows
1. Double-click `setup.bat`
2. Wait for installation to complete

### Linux/Mac
```bash
chmod +x setup.sh
./setup.sh
```

### Manual Installation
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## Usage

### Option 1: GUI (Recommended for Beginners)
```bash
python gui_app.py
```
- Click buttons to control
- Visual interface
- Easy to use

### Option 2: Command Line (More Flexible)

**Webcam:**
```bash
python detector.py
```

**Video:**
```bash
python detector.py --mode video --source video.mp4 --output result.mp4
```

**Image:**
```bash
python detector.py --mode image --source photo.jpg --output result.jpg
```

## Keyboard Controls (Command Line)
- `q` - Quit
- `s` - Save screenshot

## Tips
1. Start with webcam mode to test
2. Use `yolov8n.pt` for speed (default)
3. Use `yolov8m.pt` for accuracy
4. Lower confidence (0.3) to see more detections
5. Higher confidence (0.7) for only clear detections

## Troubleshooting

**Camera not working?**
```bash
python detector.py --source 1
```
Try different camera IDs: 0, 1, 2...

**Slow performance?**
- Use smaller model: `--model yolov8n.pt`
- Close other apps
- Check if you have GPU

**Import errors?**
```bash
pip install --upgrade -r requirements.txt
```

## Next Steps
- Read full `README.md` for detailed info
- Check `examples.py` for code examples
- Try different models and settings
- Have fun! 🎉
