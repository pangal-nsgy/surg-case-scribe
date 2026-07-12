#!/bin/bash

# Display intro message
echo "Setting up local environment for CPT Code Processor"
echo "=================================================="

# Check if .env.local exists and source it if it does
if [ -f .env.local ]; then
    echo "Loading environment variables from .env.local..."
    export $(grep -v '^#' .env.local | xargs)
fi

# Check if OpenAI API key is set
if [ -z "$OPENAI_API_KEY" ]; then
    echo "Error: OPENAI_API_KEY environment variable not set."
    echo "Please add your OpenAI API key to .env.local file."
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &>/dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3 before continuing."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &>/dev/null; then
    echo "Error: pip3 is not installed."
    echo "Please install pip3 before continuing."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing required packages..."
pip install -r src/requirements.txt

# Create symbolic link for data directory
if [ ! -L "src/data" ] && [ -d "app/data" ]; then
    echo "Creating symbolic link for data directory..."
    ln -s "$(pwd)/app/data" "$(pwd)/src/data"
fi

# Copy sample data file to the root directory if not already there
if [ ! -f "sample_cases.csv" ]; then
    echo "Copying sample cases CSV file to root directory..."
    cp app/data/sample_cases.csv ./
fi

# Print success message
echo ""
echo "Setup complete!"
echo "To test the CPT code processor, run:"
echo "$ source venv/bin/activate  # If not already activated"
echo "$ python src/test_cpt_processor.py"
echo ""
echo "Note: Make sure your OpenAI API key is set in the .env.local file." 