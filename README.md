# Study Timer

Pomodoro-style study timer with session tracking and productivity analytics.

## Features
- Customizable work/break intervals
- Session tracking with subjects
- Daily/weekly productivity stats
- Streak tracking
- Break reminders
- Sound notifications
- Export study logs

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
# Start a 25-min study session
python timer.py start --subject "Math" --duration 25

# Start with custom intervals
python timer.py start --subject "Physics" --work 30 --break 5

# View stats
python timer.py stats --period today
python timer.py stats --period week

# View history
python timer.py history --days 7
```

## Pomodoro Technique
1. Work for 25 minutes (1 pomodoro)
2. Take a 5-minute break
3. After 4 pomodoros, take a 15-30 min break
4. Repeat
