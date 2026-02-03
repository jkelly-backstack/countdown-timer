#!/usr/bin/env python3
"""
Countdown Timer - Count down to a target date with notifications.
"""

import time
import argparse
import json
import os
from datetime import datetime, timedelta
from typing import Optional


def parse_duration(duration_str: str) -> int:
    """Parse duration string to seconds."""
    units = {
        's': 1,
        'm': 60,
        'h': 3600,
        'd': 86400,
        'w': 604800,
    }
    
    total = 0
    current = ''
    for char in duration_str:
        if char.isdigit() or char == '.':
            current += char
        elif char.lower() in units:
            total += float(current) * units[char.lower()]
            current = ''
    return int(total)


def countdown_to_date(target: str, format: str = '%Y-%m-%d %H:%M:%S') -> dict:
    """Calculate countdown to a specific date."""
    try:
        target_dt = datetime.strptime(target, format)
        now = datetime.now()
        diff = target_dt - now
        
        return {
            'target': target,
            'remaining_seconds': max(0, int(diff.total_seconds())),
            'remaining': str(diff) if diff.total_seconds() > 0 else "Passed",
            'days': diff.days,
            'hours': diff.seconds // 3600,
            'minutes': (diff.seconds % 3600) // 60,
            'seconds': diff.seconds % 60,
            'passed': diff.total_seconds() < 0
        }
    except ValueError as e:
        return {'error': str(e)}


def countdown_from_now(seconds: int, interval: int = 1) -> None:
    """Run interactive countdown."""
    end_time = time.time() + seconds
    
    while time.time() < end_time:
        remaining = int(end_time - time.time())
        hours, rem = divmod(remaining, 3600)
        minutes, seconds = divmod(rem, 60)
        
        print(f"\r{hours:02d}:{minutes:02d}:{seconds:02d}", end='', flush=True)
        time.sleep(interval)
    
    print("\n⏰ Time's up!")
    # Optional: play notification sound
    print('\a')


def main():
    parser = argparse.ArgumentParser(
        description="Countdown timer and date calculator"
    )
    parser.add_argument('target', nargs='?', help='Target date or duration (e.g., "2026-12-31" or "1h30m")')
    parser.add_argument('-f', '--format', default='%Y-%m-%d %H:%M:%S', help='Date format')
    parser.add_argument('-r', '--run', action='store_true', help='Run interactive countdown')
    parser.add_argument('-s', '--seconds', type=int, help='Seconds to count down')
    parser.add_argument('-i', '--interval', type=int, default=1, help='Update interval in seconds')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    if args.run or args.seconds:
        seconds = args.seconds or parse_duration(args.target)
        print(f"Starting countdown: {seconds} seconds")
        countdown_from_now(seconds, args.interval)
        return
    
    if args.target:
        # Try parsing as date first
        result = countdown_to_date(args.target, args.format)
        if 'error' in result:
            # Try as duration
            try:
                seconds = parse_duration(args.target)
                now = datetime.now()
                target_dt = now + timedelta(seconds=seconds)
                result = countdown_to_date(target_dt.strftime(args.format), args.format)
            except:
                result = {'error': 'Invalid date or duration'}
        
        print(json.dumps(result, indent=2) if args.json else 
              f"{result.get('remaining', result.get('error'))}")
        return
    
    parser.print_help()


if __name__ == "__main__":
    main()
