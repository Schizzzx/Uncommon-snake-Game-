#!/bin/bash

echo "Starting Snake Game..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 not found! Please install Python 3.8 or higher."
    echo "On macOS: brew install python3"
    echo "On Ubuntu/Debian: sudo apt install python3 python3-venv"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "snake_game_env" ]; then
    echo "Creating virtual environment..."
    python3 -m venv snake_game_env
    if [ $? -ne 0 ]; then
        echo "Failed to create virtual environment!"
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source snake_game_env/bin/activate

# Install dependencies if needed
if [ ! -d "snake_game_env/lib/python*/site-packages/pygame" ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "Failed to install dependencies!"
        exit 1
    fi
fi

# Run the game
echo "Starting the game..."
python snake_game.py

# Check exit status
if [ $? -ne 0 ]; then
    echo
    echo "Game exited with an error."
fi
