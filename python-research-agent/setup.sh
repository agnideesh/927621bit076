#!/bin/bash
# Setup script for Deep Research Agent

set -e

echo "=================================================="
echo "  Deep Research Agent - Setup Script"
echo "=================================================="
echo ""

# Check Python version
echo "Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    echo "✓ Python $PYTHON_VERSION found"
else
    echo "✗ Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Install pip
echo ""
echo "Ensuring pip is installed..."
if python3 -m pip --version &> /dev/null; then
    echo "✓ pip is already installed"
else
    echo "Installing pip..."
    python3 -m ensurepip --default-pip
    echo "✓ pip installed successfully"
fi

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt --user --quiet
if [ $? -eq 0 ]; then
    echo "✓ All dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi

# Create .env file if it doesn't exist
echo ""
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your GEMINI_API_KEY"
    echo "   Get your free API key from: https://ai.google.dev/gemini-api/docs/api-key"
else
    echo "✓ .env file already exists"
fi

# Make scripts executable
echo ""
echo "Making scripts executable..."
chmod +x research_agent.py demo.py
echo "✓ Scripts are now executable"

# Run demo
echo ""
echo "=================================================="
echo "  Setup Complete!"
echo "=================================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Add your Gemini API key to .env file:"
echo "   nano .env"
echo ""
echo "2. Run the demo to learn about the agent:"
echo "   python3 demo.py"
echo ""
echo "3. Start the research agent:"
echo "   python3 research_agent.py"
echo ""
echo "For more information, see README.md or QUICKSTART.md"
echo ""
