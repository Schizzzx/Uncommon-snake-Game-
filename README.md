# Snake Game - Advanced Python Game

A feature-rich Snake game built with Python and Pygame, featuring multiple game modes, achievements system, records tracking, and multi-language support.

## Features

### Core Gameplay
- **Classic Mode**: Traditional snake gameplay with growing obstacles
- **Time Attack**: Score as many points as possible in 2 minutes
- **Speedrun**: Reach target score as fast as possible
- **Maze Mode**: Navigate through maze-like obstacle patterns
- **Challenge Mode**: Complete specific objectives

### Advanced Systems
- **Achievements System**: 15+ unlockable achievements with progress tracking
- **Records System**: Top 3 scores per mode with timestamps
- **Power-ups**: Shield, Ghost Mode, Speed Boost
- **Super Food**: Special food items worth 5 points
- **Dynamic Obstacles**: Moving obstacles that adapt to game speed

### User Experience
- **Multi-language Support**: English, Russian, Latvian
- **Adaptive UI**: Button sizes automatically adjust to text length
- **Settings Persistence**: Game preferences saved between sessions
- **Customizable Field Size**: Small, Medium, Large
- **Adjustable Game Speed**: Slow, Normal, Fast, Very Fast

## Installation

### Prerequisites
- Python 3.8 or higher
- Pygame 2.5.0 or higher

### Setup

#### Windows Users
1. Clone the repository:
```cmd
git clone https://github.com/yourusername/snake-game.git
cd snake-game
```

2. Create a virtual environment:
```cmd
python -m venv snake_game_env
snake_game_env\Scripts\activate
```

3. Install dependencies:
```cmd
pip install -r requirements.txt
```

4. Run the game:
```cmd
python snake_game.py
```

**Easy Start (Windows)**: Double-click `run_game.bat` for automatic setup and launch!

#### macOS/Linux Users
1. Clone the repository:
```bash
git clone https://github.com/yourusername/snake-game.git
cd snake-game
```

2. Create a virtual environment:
```bash
python -m venv snake_game_env
source snake_game_env/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the game:
```bash
python snake_game.py
```

**Easy Start (macOS/Linux)**: Run `./run_game.sh` for automatic setup and launch!

## How to Play

### Controls
- **Arrow Keys** or **WASD**: Move the snake
- **ESC**: Return to main menu / Exit
- **Mouse**: Navigate menus and settings

### Game Modes
- **Classic**: Survive as long as possible, avoid obstacles
- **Time Attack**: Score points within 2-minute time limit
- **Speedrun**: Reach 50 points as quickly as possible
- **Maze**: Navigate through complex obstacle patterns
- **Challenge**: Complete specific objectives

### Power-ups
- **Shield**: Protects from one collision
- **Ghost Mode**: Pass through obstacles
- **Speed Boost**: Temporary movement speed increase

## Achievements

The game features 15+ achievements across different categories:

- **First Blood**: Eat your first food
- **Sniper**: Eat 10 food without hitting obstacles
- **Wall Breaker**: Pass through 50 obstacles using teleportation
- **Speed Demon**: Score 100 points in 3 minutes
- **Survivor**: Survive for 5 minutes in classic mode
- **Glutton**: Eat 100 food in one game
- **Power User**: Use 20 power-ups in one game
- **Super Eater**: Eat 10 super food
- **Ghost Master**: Use ghost mode for 60 seconds total
- **Shield Expert**: Block 25 collisions with shield
- **Speedster**: Use speed boost for 30 seconds total
- **Maze Runner**: Complete maze mode 5 times
- **Challenger**: Complete 10 challenge tasks
- **Time Master**: Score 150+ points in time attack
- **Perfectionist**: Complete speedrun in under 60 seconds

## Configuration

### Settings
- **Language**: English, Russian, Latvian
- **Field Size**: Small (600x450), Medium (800x600), Large (1000x750)
- **Game Speed**: Slow (200ms), Normal (150ms), Fast (100ms), Very Fast (75ms)

### User Data
The game automatically creates and manages:
- `game_settings.json`: User preferences
- `game_records.json`: High scores and records
- `game_achievements.json`: Achievement progress

**Important**: Each user gets their own separate data files. When you clone and run the game, you'll start with fresh settings, records, and achievements. This is normal and expected behavior.

## Localization

Full support for three languages:
- **English**: Default language
- **Russian (Русский)**: Complete translation
- **Latvian (Latviešu)**: Full localization

All UI elements, achievements, and game text are localized.

## Project Structure

```
snake_game/
├── snake_game.py          # Main game file
├── requirements.txt       # Python dependencies
├── .gitignore           # Git ignore rules
├── env_example.txt      # Configuration template
├── README.md            # This file
├── CHANGELOG.md         # Development history
├── SETTINGS_GUIDE.md    # Settings documentation
└── RECORDS_GUIDE.md     # Records system guide
```

## Development

### Architecture
- **Object-Oriented Design**: Clean separation of concerns
- **State Management**: Enum-based game state system
- **Event-Driven**: Pygame event handling
- **Modular Components**: Separate classes for different game systems

### Key Classes
- `Game`: Main game logic and rendering
- `Snake`: Snake movement and collision detection
- `AchievementsManager`: Achievement tracking and notifications
- `RecordsManager`: High score management
- `Localization`: Multi-language text system
- `Settings`: User preferences management

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Performance

- **Target FPS**: 60 FPS
- **Memory Usage**: Minimal (text-based graphics)
- **Cross-platform**: Windows, macOS, Linux
- **Scalable**: Adapts to different screen resolutions

## Known Issues

- None currently reported

## Future Features

- [ ] Sound effects and background music
- [ ] Additional game modes
- [ ] Online leaderboards
- [ ] Custom skins and themes
- [ ] Mobile support

## Support

If you encounter any issues or have questions:
1. Check the documentation files
2. Search existing issues
3. Create a new issue with detailed information

## Troubleshooting

### Common Issues

#### Game Won't Start
- **Python not found**: Make sure Python 3.8+ is installed and in PATH
- **Pygame not found**: Run `pip install -r requirements.txt` in your virtual environment
- **Virtual environment not activated**: Make sure you see `(snake_game_env)` in your terminal

#### Performance Issues
- **Low FPS**: Close other applications, reduce game speed in settings
- **High memory usage**: Restart the game periodically
- **Slow loading**: First startup may be slower due to file creation

#### Data Issues
- **Settings not saving**: Check file permissions in the game directory
- **Achievements not unlocking**: Verify the game has write access to the directory
- **Records not showing**: Check if `game_records.json` exists in the game folder

### Windows-Specific Notes
- Use Command Prompt or PowerShell (not Git Bash for virtual environment)
- If you get "python not found", try using `py` instead of `python`
- Virtual environment activation: `snake_game_env\Scripts\activate`
- File paths use backslashes: `C:\Users\YourName\Desktop\snake-game`

### macOS/Linux Notes
- Virtual environment activation: `source snake_game_env/bin/activate`
- File paths use forward slashes: `/home/username/Desktop/snake-game`
- If you get permission errors, check file permissions with `ls -la`

## Acknowledgments

- Built with [Pygame](https://www.pygame.org/)
- Inspired by classic Snake games
- Community feedback and testing

---

**Enjoy playing Snake Game!**