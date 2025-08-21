# Snake Game - Records System Guide

## Overview

The Snake Game now features a comprehensive records system that tracks your best performances across all game modes. The system automatically saves your top 3 scores for each mode with timestamps.

## Features

### Automatic Record Tracking
- **Top 3 Records** per game mode
- **Date and Time** of each record
- **Game Duration** for time-based modes
- **Automatic Saving** to `game_records.json`

### Multi-Language Support
- **English**: Full interface
- **Russian** (Русский): Complete localization
- **Latvian** (Latviešu): Full translation

### Game Modes Tracked
1. **Classic Mode** - Highest scores
2. **Time Attack** - Best scores in 2 minutes
3. **Speedrun** - Fastest times to reach 50 points
4. **Maze Mode** - Best navigation scores
5. **Challenge Mode** - Task completion records

## How It Works

### Score Calculation
- **Base Score**: Points from eating food
- **Super Food Bonus**: Each super food × 3 points
- **Final Score**: Base score + super food bonus

### Record Ranking
- **Classic/Time Attack/Maze/Challenge**: Higher score = better rank
- **Speedrun**: Reaching target score faster = better rank
- **Ties**: Earlier achievement gets priority

### New Record Detection
- Automatic notification when you achieve a new personal best
- Golden "NEW RECORD!" message on game over screen
- Records are immediately saved and ranked

## Records Menu

### Navigation
- **Access**: Click "Records" button on main menu
- **Mode Selection**: Click tabs to switch between game modes
- **Back**: ESC key or "Back" button

### Display Information
- **Rank**: Gold (1st), Silver (2nd), Bronze (3rd)
- **Score**: Final score including bonuses
- **Date**: When the record was achieved
- **Time**: For speedrun and time attack modes

### Color Coding
- **Gold (#FFD700)**: 1st place
- **Silver (#C0C0C0)**: 2nd place  
- **Bronze (#CD7F32)**: 3rd place
- **White**: Score and date information
- **Gray**: Time details

## File Structure

### Records File: `game_records.json`
```json
{
  "classic": [
    {
      "score": 25,
      "date": "2024-01-15 14:30:22",
      "time": 180.5
    }
  ],
  "time_attack": [...],
  "speedrun": [...],
  "maze": [...],
  "challenge": [...]
}
```

### Settings Integration
- Records system respects language settings
- Display formats adapt to selected language
- Automatic language switching updates records menu

## Technical Details

### Data Storage
- **Format**: JSON for human readability
- **Location**: Same directory as game
- **Backup**: Manual backup recommended for important records
- **Corruption Protection**: Automatic fallback to empty records

### Performance
- **Load Time**: Instant loading on game start
- **Save Time**: Immediate save after each game
- **Memory Usage**: Minimal (only top 3 per mode)

### Sorting Logic
```python
# Most modes: Higher score is better
records.sort(key=lambda x: x['score'], reverse=True)

# Speedrun: Lower time is better (if target reached)
records.sort(key=lambda x: (x['score'], -x.get('time', float('inf'))))
```

## Localized Strings

### English
- "No records yet"
- "NEW RECORD!"
- "Date", "Score", "Time"

### Russian (Русский)
- "Пока нет рекордов"
- "НОВЫЙ РЕКОРД!"
- "Дата", "Счет", "Время"

### Latvian (Latviešu)
- "Vēl nav rekordu"
- "JAUNS REKORDS!"
- "Datums", "Rezultāts", "Laiks"

## Tips for Better Records

### Strategy
1. **Collect Super Food** - 3x bonus points
2. **Use Power-ups Wisely** - Shield and ghost mode for safety
3. **Plan Routes** - Avoid getting trapped
4. **Practice Modes** - Each mode has different optimal strategies

### Mode-Specific Tips

#### Classic Mode
- Focus on survival and steady growth
- Super food doesn't trigger obstacles
- Use screen wrapping strategically

#### Time Attack
- Balance risk vs. reward in 2 minutes
- Collect power-ups for safety
- Don't waste time on difficult super food

#### Speedrun
- Prioritize speed over safety once target is near
- Use speed boost power-ups effectively
- Learn optimal paths through obstacles

#### Maze Mode
- Memorize safe passages
- Use walls for protection
- Plan escape routes

#### Challenge Mode
- Complete objectives efficiently
- Balance multiple task requirements
- Use appropriate strategies per challenge

## Troubleshooting

### Missing Records
- Check `game_records.json` exists in game directory
- Verify file permissions (read/write access)
- Restart game if records don't appear

### Corrupted Records
- Delete `game_records.json` to reset all records
- Game will create new empty records file
- Previous records cannot be recovered

### Display Issues
- Switch languages to refresh display
- Restart game if formatting is incorrect
- Check that all fonts are loading properly

---

*The records system adds competitive elements and long-term goals to enhance your Snake Game experience!*
