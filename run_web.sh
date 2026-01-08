#!/bin/bash
# AI PowerPoint Generator - Web Interface Launcher

echo ""
echo "========================================"
echo "  AI PowerPoint Generator - Web App"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment"
        echo "Please ensure Python 3.9+ is installed"
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade dependencies
echo ""
echo "Installing dependencies..."
python -m pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Failed to install dependencies"
    exit 1
fi

# Create necessary directories
mkdir -p data/uploads
mkdir -p output/charts

# Check for API key
if [ ! -f ".env" ]; then
    echo ""
    echo "========================================"
    echo "  IMPORTANT: API Key Setup"
    echo "========================================"
    echo ""
    echo "No .env file found. You'll need to set your API key in the web interface."
    echo ""
    echo "Get your free API key from:"
    echo "https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Press Enter to continue..."
fi

# Launch Streamlit app
echo ""
echo "========================================"
echo "  Launching Web Interface..."
echo "========================================"
echo ""
echo "The app will open in your default browser."
echo "Press Ctrl+C to stop the server."
echo ""

streamlit run web_app.py
