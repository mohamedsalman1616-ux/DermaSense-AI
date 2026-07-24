#!/bin/bash
# DermaSense AI - Setup Script

echo "🎯 Setting up DermaSense AI Backend..."

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# For Linux/Mac:
source venv/bin/activate
# For Windows, use: venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install dependencies
pip install Flask==2.3.3 Flask-CORS==4.0.0 opencv-python==4.8.0.76 numpy==1.24.3 Pillow==10.0.0 Werkzeug==2.3.7

echo "✅ Setup complete!"
echo "🚀 To start the backend, run:"
echo "   source venv/bin/activate  # On Linux/Mac"
echo "   python app.py"
echo ""
echo "   OR on Windows:"
echo "   venv\Scripts\activate"
echo "   python app.py"
