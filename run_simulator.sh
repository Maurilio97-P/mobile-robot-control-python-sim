#!/bin/bash
# Mobile Robot Simulator - Quick Launch (Mac/Linux)
# Run with: ./run_simulator.sh

echo ""
echo "========================================"
echo "  Mobile Robot Simulator"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run setup first."
    exit 1
fi

echo "Starting simulator..."
echo ""

# Activate venv and run simulator
source venv/bin/activate
cd simulator
python main.py
cd ..

echo ""
echo "Simulator closed."
