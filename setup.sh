#!/bin/bash

echo "========================================"
echo "Real-Time Object Detector - Setup"
echo "========================================"
echo

echo "Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "Error: Failed to create virtual environment"
    echo "Make sure Python 3.8+ is installed"
    exit 1
fi

echo
echo "Activating virtual environment..."
source venv/bin/activate

echo
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo
echo "========================================"
echo "Installation Complete!"
echo "========================================"
echo
echo "To run the detector:"
echo "  1. Activate environment: source venv/bin/activate"
echo "  2. Command Line: python detector.py"
echo "  3. GUI App: python gui_app.py"
echo
echo "For more information, see README.md"
echo
