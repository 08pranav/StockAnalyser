#!/bin/bash

# StockAnalyser Setup Script
# This script sets up the development environment for StockAnalyser

echo "🚀 Setting up StockAnalyser..."
echo "================================"

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1)
echo "✅ Found: $python_version"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "🎉 Setup complete!"
echo "================================"
echo "To run the application:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run the app: python app.py"
echo "3. Open browser: http://127.0.0.1:5000"
echo ""
echo "To run command-line demo: python StockAnalysis.py"
echo "To run quick demo: python stock_demo.py"
echo ""
echo "Happy stock analyzing! 📈"