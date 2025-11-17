#!/bin/bash

# Start script for Streamlit Portfolio App
# This script activates the virtual environment and launches the Streamlit app

echo "🚀 Starting Streamlit Portfolio Analytics App..."
echo ""

# Navigate to project directory
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: uv venv --python 3.12 && source .venv/bin/activate && uv pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "✓ Activating virtual environment..."
source .venv/bin/activate

# Check if data file exists
if [ ! -f "data/StudentPerformanceFactors.csv" ]; then
    echo "❌ Data file not found at data/StudentPerformanceFactors.csv"
    echo "Please ensure the dataset is in the data/ directory"
    exit 1
fi

# Start Streamlit
echo "✓ Launching Streamlit app..."
echo ""
echo "📊 Your app will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
