# Countdown Timer

Count down to a target date or duration.

## Features

- Count down to specific dates
- Duration-based countdowns
- Interactive countdown mode
- JSON output for automation

## Usage

### Count down to date
```bash
python countdown_timer.py "2026-12-31 23:59:59"
```

### Interactive countdown (from now)
```bash
python countdown_timer.py "1h30m" --run
# Or
python countdown_timer.py --seconds 3600 --run
```

### Duration formats
```bash
python countdown_timer.py "30m" --run   # 30 minutes
python countdown_timer.py "2h" --run    # 2 hours
python countdown_timer.py "1d" --run    # 1 day
```

### JSON output
```bash
python countdown_timer.py "2026-12-31" --json
```

## Use Cases

- Event reminders
- Project deadlines
- Meeting countdowns
- Automation triggers

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
