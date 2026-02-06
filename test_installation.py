"""
Test script to verify installation and system compatibility
Run this after installation to check if everything works
"""

import sys
import subprocess


def test_python_version():
    """Check Python version"""
    print("Checking Python version...", end=" ")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor} (requires 3.8+)")
        return False


def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    if package_name is None:
        package_name = module_name
    
    print(f"Checking {package_name}...", end=" ")
    try:
        __import__(module_name)
        print("✓")
        return True
    except ImportError as e:
        print(f"✗ ({str(e)})")
        return False


def test_opencv_camera():
    """Test if OpenCV can access camera"""
    print("Checking camera access...", end=" ")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret and frame is not None:
                print("✓")
                return True
            else:
                print("✗ (Camera opened but can't read frames)")
                return False
        else:
            print("⚠ (No camera detected - optional for video/image mode)")
            return True  # Not critical
    except Exception as e:
        print(f"✗ ({str(e)})")
        return False


def test_gpu():
    """Check GPU availability"""
    print("Checking GPU (CUDA)...", end=" ")
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            print(f"✓ {gpu_name}")
            return True
        else:
            print("⚠ Not available (CPU will be used)")
            return True  # Not critical
    except Exception as e:
        print(f"⚠ Cannot check ({str(e)})")
        return True


def test_yolo_model():
    """Test if YOLO model can be loaded"""
    print("Testing YOLO model...", end=" ")
    try:
        from ultralytics import YOLO
        model = YOLO('yolov8n.pt')  # Will download if not present
        print("✓ (Model ready)")
        return True
    except Exception as e:
        print(f"✗ ({str(e)})")
        return False


def main():
    print("=" * 60)
    print("Real-Time Object Detector - System Check")
    print("=" * 60)
    print()
    
    results = []
    
    # Critical tests
    print("Critical Components:")
    print("-" * 60)
    results.append(("Python Version", test_python_version()))
    results.append(("OpenCV", test_import("cv2", "opencv-python")))
    results.append(("Ultralytics", test_import("ultralytics")))
    results.append(("NumPy", test_import("numpy")))
    results.append(("Pillow", test_import("PIL", "Pillow")))
    results.append(("PyTorch", test_import("torch")))
    
    print()
    print("System Tests:")
    print("-" * 60)
    results.append(("Camera Access", test_opencv_camera()))
    results.append(("GPU Acceleration", test_gpu()))
    
    print()
    print("Model Test:")
    print("-" * 60)
    results.append(("YOLO Model", test_yolo_model()))
    
    # Summary
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"Tests passed: {passed}/{total}")
    print()
    
    if passed == total:
        print("✓ All tests passed! System is ready.")
        print()
        print("You can now run:")
        print("  • python detector.py (command line)")
        print("  • python gui_app.py (GUI)")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print()
        print("Common solutions:")
        print("  • Reinstall dependencies: pip install -r requirements.txt")
        print("  • Update pip: pip install --upgrade pip")
        print("  • Check Python version: python --version")
        print()
        print("If camera test failed:")
        print("  • Camera is optional for video/image detection")
        print("  • Try different camera ID: python detector.py --source 1")
        print()
        print("If GPU test failed:")
        print("  • GPU is optional, CPU will work but slower")
        print("  • Install CUDA: https://pytorch.org/get-started/locally/")
    
    print()
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
