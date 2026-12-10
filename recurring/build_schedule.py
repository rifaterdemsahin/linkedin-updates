#!/usr/bin/env python3
"""Rebuild SCHEDULE.md and recurring/schedule.json from POST_LOG.md, skool-posts.json and rca-posts.json.

Run after changing any of them: python3 recurring/build_schedule.py
"""
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
rows = []

for line in (HERE / "POST_LOG.md").read_text().splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) < 5 or not re.match(r"\w{3} \d+ \w{3} \d{4}$", c[0]):
        continue
    event = datetime.strptime(c[0], "%a %d %b %Y").date()
    kind = "Sunday Cohort" if c[1] == "RT-01" else "Venture Café London"
    m = re.match(r"\w{3} (\d+ \w{3})(?: (\d{4}))? (\d\d:\d\d)", c[3])
    if m:
        post = datetime.strptime(f"{m[1]} {m[2] or event.year}", "%d %b %Y").date()
        at = m[3]
    else:
        post, at = event - timedelta(days=2), ""
    url = re.search(r"\((https?://[^)]+)\)", c[4])
    rows.append(dict(date=post.isoformat(), time=at, task=kind,
                     title=f"For the event on {event:%a} {event.day} {event:%b}",
                     status=c[2], url=url[1] if url else ""))

for name, task in [("skool-posts.json", "Skool board"), ("rca-posts.json", "Tech: RCA")]:
    for p in json.loads((HERE / name).read_text()):
        rows.append(dict(date=p["date"], time="08:30", task=task, title=p["title"],
                         status=p["status"], url=p["url"]))

rows.sort(key=lambda r: r["date"])
days = [r["date"] for r in rows if r["status"] != "skipped"]
assert len(days) == len(set(days)), "two posts on one day"
(HERE / "schedule.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")

counts = {}
for r in rows:
    counts[r["status"]] = counts.get(r["status"], 0) + 1
md = ["# LinkedIn posting schedule", "",
      "Built by `recurring/build_schedule.py`. Do not edit by hand. "
      "Live page: <https://rifaterdemsahin.github.io/linkedin-updates/schedule.html>", "",
      ", ".join(f"{n} {s}" for s, n in counts.items()) + ". All times are London time.", "",
      "| Post date | Time | Task | Post | Status |", "| :--- | :--- | :--- | :--- | :--- |"]
for r in rows:
    d = date.fromisoformat(r["date"])
    title = f"[{r['title']}]({r['url']})" if r["url"] else r["title"]
    md.append(f"| {d:%a} {d.day} {d:%b %Y} | {r['time']} | {r['task']} | {title} | {r['status']} |")
(HERE.parent / "SCHEDULE.md").write_text("\n".join(md) + "\n")
print(counts)
