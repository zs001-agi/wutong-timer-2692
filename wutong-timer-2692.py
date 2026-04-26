#!/usr/bin/env python3

import argparse
import os
import signal
import subprocess
from datetime import timedelta

def countdown(minutes):
    seconds = minutes * 60
    while seconds:
        mins, secs = divmod(seconds, 60)
        timeformat = '{:02d}:{:02d}'.format(mins, secs)
        print(timeformat, end='\r')
        time.sleep(1)
        seconds -= 1
    print("Time's up!")

def send_notification(message):
    os.system(f'notify-send "Timer" "{message}"')

def main():
    parser = argparse.ArgumentParser(description='Pomodoro Timer CLI with notifications')
    parser.add_argument('--help', action='help', help='Show this help message and exit')
    parser.add_argument('--json', action='store_true', help='Output timer data in JSON format')
    parser.add_argument('--output', type=str, help='Save timer output to a file')
    args = parser.parse_args()

    try:
        countdown(25)  # 25 minutes for Pomodoro
        send_notification("Pomodoro finished!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()