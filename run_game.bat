@echo off
echo Starting Snake Game...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found! Please install Python 3.8 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "snake_game_env" (
    echo Creating virtual environment...
    python -m venv snake_game_env
    if errorlevel 1 (
        echo Failed to create virtual environment!
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call snake_game_env\Scripts\activate

REM Install dependencies if needed
if not exist "snake_game_env\Lib\site-packages\pygame" (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Failed to install dependencies!
        pause
        exit /b 1
    )
)

REM Run the game
echo Starting the game...
python snake_game.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo Game exited with an error. Press any key to close.
    pause
)
