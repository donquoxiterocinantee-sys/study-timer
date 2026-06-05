#!/usr/bin/env python3
"""Study Timer — Pomodoro productivity tracker."""

import argparse
import json
import os
import time
from datetime import datetime, timedelta

DATA_FILE = "study_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"sessions": [], "settings": {"work_min": 25, "break_min": 5, "long_break_min": 15}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def start_session(args):
    data = load_data()
    work_min = args.work or args.duration or data["settings"]["work_min"]
    break_min = args.break_ or data["settings"]["break_min"]
    
    print(f"\nStudy Session: {args.subject}")
    print(f"Duration: {work_min} minutes")
    print(f"{'='*40}")
    print("Timer started! Focus mode ON.")
    
    start_time = time.time()
    try:
        for remaining in range(work_min * 60, 0, -1):
            mins, secs = divmod(remaining, 60)
            print(f"\r  {mins:02d}:{secs:02d} remaining", end="", flush=True)
            time.sleep(1)
        print(f"\n\nSession complete!")
    except KeyboardInterrupt:
        elapsed = (time.time() - start_time) / 60
        print(f"\n\nSession interrupted after {elapsed:.1f} minutes")
    
    session = {
        "subject": args.subject,
        "duration_min": work_min,
        "completed": True,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M"),
        "timestamp": datetime.now().isoformat()
    }
    data["sessions"].append(session)
    save_data(data)
    print(f"Break time: {break_min} minutes")

def show_stats(args):
    data = load_data()
    today = datetime.now().strftime("%Y-%m-%d")
    week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    
    if args.period == "today":
        sessions = [s for s in data["sessions"] if s["date"] == today]
    elif args.period == "week":
        sessions = [s for s in data["sessions"] if s["date"] >= week_ago]
    else:
        sessions = data["sessions"]
    
    total_min = sum(s["duration_min"] for s in sessions)
    subjects = {}
    for s in sessions:
        subjects[s["subject"]] = subjects.get(s["subject"], 0) + s["duration_min"]
    
    print(f"\n{'='*50}")
    print(f" Study Stats ({args.period})")
    print(f"{'='*50}")
    print(f"  Sessions: {len(sessions)}")
    print(f"  Total time: {total_min} min ({total_min/60:.1f} hours)")
    
    if subjects:
        print(f"\n  By Subject:")
        for subj, mins in sorted(subjects.items(), key=lambda x: -x[1]):
            bar = "█" * (mins // 10) + "░" * (10 - mins // 10)
            print(f"    {subj:20s} {bar} {mins} min")

def show_history(args):
    data = load_data()
    sessions = data["sessions"][-20:]
    
    print(f"\n{'='*50}")
    print(f" Study History (last {len(sessions)} sessions)")
    print(f"{'='*50}")
    for s in sessions:
        print(f"  {s['date']} {s['time']} | {s['subject']:15s} | {s['duration_min']} min")

def main():
    parser = argparse.ArgumentParser(description="Study Timer")
    sub = parser.add_subparsers(dest="command")
    
    start_p = sub.add_parser("start", help="Start study session")
    start_p.add_argument("--subject", required=True)
    start_p.add_argument("--duration", type=int)
    start_p.add_argument("--work", type=int)
    start_p.add_argument("--break_", type=int, dest="break_")
    
    stats_p = sub.add_parser("stats", help="View statistics")
    stats_p.add_argument("--period", default="today", choices=["today", "week", "all"])
    
    sub.add_parser("history", help="View history")
    
    args = parser.parse_args()
    if args.command == "start": start_session(args)
    elif args.command == "stats": show_stats(args)
    elif args.command == "history": show_history(args)
    else: parser.print_help()

if __name__ == "__main__":
    main()
