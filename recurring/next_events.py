#!/usr/bin/env python3
"""Print upcoming events with their dated Skool links and LinkedIn post slots.

Usage: python3 recurring/next_events.py [weeks] [YYYY-MM-DD start]
Skool's `eoid` is the occurrence start as a UTC Unix timestamp, so it is
computed from London local time (this keeps it right when clocks change).
"""
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

LONDON = ZoneInfo("Europe/London")
BASE = "https://www.skool.com/delivery-pilot-8938/calendar"
POST_TIME = time(8, 30)

# weekday: Mon=0 ... Sun=6. lead = days before the event that the post goes out.
EVENTS = [
    dict(id="RT-01", name="Sunday Cohort", weekday=6, start=time(13, 30), lead=2,
         eid="da952abc91c44fc780bcdee41f3f57b7", skip={}),
    dict(id="RT-02", name="Thursday Venture Café", weekday=3, start=time(18, 0), lead=2,
         eid="0b7a94dd85394a6eae8f552bfa205780",
         skip={date(2026, 12, 24): "no gathering listed by Venture Café London",
               date(2026, 12, 31): "no gathering listed by Venture Café London",
               date(2027, 2, 11): "no gathering listed by Venture Café London"}),
]


def occurrences(start, weeks):
    for ev in EVENTS:
        first = start + timedelta(days=(ev["weekday"] - start.weekday()) % 7)
        for i in range(weeks):
            yield first + timedelta(weeks=i), ev


def main():
    weeks = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    start = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now(LONDON).date()
    for day, ev in sorted(occurrences(start, weeks), key=lambda x: x[0]):
        when = datetime.combine(day, ev["start"], LONDON)
        print(f"{ev['id']} {ev['name']}: {when:%a %d %b %Y %H:%M} London")
        if day in ev["skip"]:
            print(f"  SKIP: {ev['skip'][day]}\n")
            continue
        slot = datetime.combine(day - timedelta(days=ev["lead"]), POST_TIME, LONDON)
        print(f"  Post at: {slot:%a %d %b %Y %H:%M} London")
        print(f"  Link:    {BASE}?eid={ev['eid']}&eoid={int(when.timestamp())}\n")


if __name__ == "__main__":
    main()
