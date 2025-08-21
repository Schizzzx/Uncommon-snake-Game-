# Contributing to Snake Game

Thank you for your interest in contributing to Snake Game! This document provides guidelines and information for contributors.

## How to Contribute

### Types of Contributions

We welcome various types of contributions:

- **Bug Reports**: Report issues you encounter
- **Feature Requests**: Suggest new features or improvements
- **Code Contributions**: Submit pull requests with code changes
- **Documentation**: Improve or translate documentation
- **Testing**: Test the game and report findings
- **Localization**: Add new languages or improve existing translations

### Getting Started

1. **Fork the Repository**: Click the "Fork" button on GitHub
2. **Clone Your Fork**: `git clone https://github.com/yourusername/snake-game.git`
3. **Create a Branch**: `git checkout -b feature/your-feature-name`
4. **Make Changes**: Implement your improvements
5. **Test Your Changes**: Ensure the game runs without errors
6. **Commit Changes**: `git commit -m "Add: description of your changes"`
7. **Push to Your Fork**: `git push origin feature/your-feature-name`
8. **Submit Pull Request**: Create a PR from your fork to the main repository

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Pygame 2.5.0 or higher
- Git

### Environment Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/snake-game.git
cd snake-game

# Create virtual environment
python -m venv snake_game_env
source snake_game_env/bin/activate  # On Windows: snake_game_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the game
python snake_game.py
```

### Development Dependencies

For development work, install additional tools:

```bash
pip install -r requirements.txt[dev]
```

## Code Style Guidelines

### Python Code Style

- Follow **PEP 8** style guidelines
- Use **4 spaces** for indentation (no tabs)
- Keep lines under **120 characters**
- Use **descriptive variable names**
- Add **docstrings** for functions and classes
- Include **type hints** where appropriate

### Example Code Style

```python
def calculate_score(food_eaten: int, power_ups_used: int) -> int:
    """
    Calculate the player's score based on game actions.
    
    Args:
        food_eaten: Number of food items consumed
        power_ups_used: Number of power-ups activated
        
    Returns:
        Total calculated score
    """
    base_score = food_eaten * 10
    bonus_score = power_ups_used * 5
    return base_score + bonus_score
```

### File Organization

- **snake_game.py**: Main game file
- **requirements.txt**: Python dependencies
- **README.md**: Project documentation
- **CHANGELOG.md**: Version history
- **LICENSE**: MIT License

## Testing Guidelines

### Testing Your Changes

1. **Run the Game**: Ensure it starts without errors
2. **Test New Features**: Verify new functionality works correctly
3. **Check Existing Features**: Ensure you didn't break existing functionality
4. **Cross-platform Testing**: Test on different operating systems if possible

### Testing Checklist

- [ ] Game starts without errors
- [ ] All game modes work correctly
- [ ] Settings can be changed and saved
- [ ] Achievements unlock properly
- [ ] Records are saved and displayed
- [ ] Language switching works
- [ ] No console errors or warnings

## Localization Guidelines

### Adding New Languages

1. **Create Translation**: Add new language to `Localization` class
2. **Translate All Keys**: Ensure every text element is translated
3. **Test UI Layout**: Verify text fits in buttons and menus
4. **Cultural Considerations**: Adapt text for cultural differences

### Translation Example

```python
'ru': {
    'title': 'ЗМЕЙКА',
    'select_mode': 'Выберите режим игры',
    'classic_mode': 'Классический режим',
    # ... more translations
}
```

## Bug Reports

### Before Reporting

1. **Check Existing Issues**: Search for similar problems
2. **Reproduce the Bug**: Ensure you can consistently reproduce it
3. **Check Game Version**: Note which version you're using
4. **Gather Information**: Collect relevant details

### Bug Report Template

```markdown
**Bug Description**
Brief description of the issue

**Steps to Reproduce**
1. Step one
2. Step two
3. Step three

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Environment**
- OS: [e.g., Windows 10, macOS 12, Ubuntu 20.04]
- Python Version: [e.g., 3.9.7]
- Pygame Version: [e.g., 2.5.0]
- Game Version: [e.g., 2.0.0]

**Additional Information**
Screenshots, error messages, etc.
```

## Feature Requests

### Feature Request Guidelines

- **Be Specific**: Describe the feature in detail
- **Explain Benefits**: Why would this feature be useful?
- **Consider Implementation**: Is it feasible to implement?
- **Check Existing**: Is this feature already available?

### Feature Request Template

```markdown
**Feature Description**
Detailed description of the requested feature

**Use Case**
How would this feature be used?

**Benefits**
Why would this feature be valuable?

**Implementation Ideas**
Any thoughts on how to implement this?

**Additional Context**
Screenshots, examples, etc.
```

## Pull Request Process

### Before Submitting

1. **Test Thoroughly**: Ensure all functionality works
2. **Update Documentation**: Update relevant docs if needed
3. **Check Code Style**: Follow PEP 8 guidelines
4. **Update CHANGELOG**: Add entry for your changes

### Pull Request Template

```markdown
**Description**
Brief description of changes

**Type of Change**
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Performance improvement

**Testing**
- [ ] Game runs without errors
- [ ] New features work correctly
- [ ] Existing features still work
- [ ] No console errors

**Additional Notes**
Any additional information
```

## Documentation

### Updating Documentation

- **README.md**: Update for new features or major changes
- **CHANGELOG.md**: Add entries for all changes
- **Inline Comments**: Add comments for complex code
- **Docstrings**: Document all public functions and classes

## Version Control

### Commit Message Format

Use clear, descriptive commit messages:

```
Add: achievement system with 15 unlockable achievements
Fix: collision detection edge case in maze mode
Update: Russian localization for new features
Refactor: separate achievements manager class
```

### Branch Naming

- `feature/achievement-system`
- `fix/collision-detection`
- `docs/readme-update`
- `refactor/code-organization`

## Contribution Areas

### High Priority

- Bug fixes and stability improvements
- Performance optimizations
- Accessibility improvements
- Cross-platform compatibility

### Medium Priority

- New game modes
- Additional achievements
- UI/UX improvements
- Localization additions

### Low Priority

- Cosmetic changes
- Minor feature additions
- Documentation improvements
- Code style updates

## Getting Help

### Questions and Discussion

- **GitHub Issues**: Use issues for questions and discussions
- **Pull Request Comments**: Comment on PRs for specific feedback
- **Code Reviews**: Request reviews from maintainers

### Communication Guidelines

- **Be Respectful**: Treat all contributors with respect
- **Be Patient**: Maintainers may take time to respond
- **Be Helpful**: Help other contributors when possible
- **Be Constructive**: Provide constructive feedback

## Recognition

### Contributor Recognition

- **Contributors List**: All contributors will be listed in README
- **Commit History**: Your contributions are preserved in git history
- **Release Notes**: Significant contributions mentioned in releases

## 📄 License

By contributing to Snake Game, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to Snake Game!**

Your contributions help make this game better for everyone.
