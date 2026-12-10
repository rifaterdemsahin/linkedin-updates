# 🔁 Recurring LinkedIn Tasks

Posts that go out on [Erdem's LinkedIn](https://www.linkedin.com/in/rifaterdemsahin/) every week. How to run them: [recurring/SPEC.md](recurring/SPEC.md).

| ID | Task | Event (London time) | Post goes out | Template |
| :--- | :--- | :--- | :--- | :--- |
| RT-01 | Promote the Sunday Cohort | Sundays, 1:30–2:30pm, online | Friday 8:30am | [sunday-cohort.md](recurring/sunday-cohort.md) |
| RT-02 | Promote the Thursday meetup at Venture Café London | Thursdays, 6–9pm, 1 Triton Square | Tuesday 8:30am | [thursday-venture-cafe.md](recurring/thursday-venture-cafe.md) |
| RT-03 | Share posts from the Skool public board | [Delivery Pilot board](https://www.skool.com/delivery-pilot-8938) | Mon and Wed 8:30am, on empty dates | [20 posts](recurring/skool-board-posts.md), [spec](recurring/SKOOL_BOARD_SPEC.md) |
| RT-04 | Teach one tech idea and how AI helps. First series: Root Cause Analysis | [Delivery Pilot community](https://www.skool.com/delivery-pilot-8938/about) | Thursdays 8:30am | [10 posts](recurring/rca-posts.md), [spec](recurring/TECH_POST_SPEC.md) |
| RT-05 | Invite people in Cambridge to the AI Academy workshop | Wed 23 Dec 2026, 6–8pm, Hills Road Sixth Form College | Messages from Fri 11 Dec | [spec and messages](recurring/CAMBRIDGE_EVENT_SPEC.md) |

Post times are a starting proposal. Change them in `recurring/next_events.py` and in this table.

## Current run: to 17 April 2027

On 10 Dec 2026, 21 posts were queued in LinkedIn: Sunday Cohorts to 7 March and Venture Café gatherings to 25 February. For weeks already queued, only do the checks below. From 18 January 2027, queue the rest ([post log](recurring/POST_LOG.md)).

## Weekly checklist

**Monday (covers both posts, about 10 minutes)**

- [ ] Run `python3 recurring/next_events.py 1` for this week's dates and links
- [ ] RT-02: check this Thursday is on [Venture Café London](https://community.venturecafelondon.org/?lang=en) and note its theme
- [ ] RT-01: check Sunday is still on the Skool calendar and pick the topic
- [ ] Fill in both templates; Erdem approves the text
- [ ] Schedule both in LinkedIn (clock icon)
- [ ] Add both to the [post log](recurring/POST_LOG.md)

**The following Monday**

- [ ] Fill in impressions, reactions and comments in the post log

## Dates to watch

| Date | What to do |
| :--- | :--- |
| Thu 17 Dec 2026 | On: Venture Café London calls it its last event of 2026 |
| Thu 24 and Thu 31 Dec 2026 | **Skip RT-02.** Still on the Skool calendar, but Venture Café London lists no gathering |
| Sun 27 Dec 2026 and Sun 3 Jan 2027 | On the Skool calendar. Confirm with Erdem before promoting |
| Thu 7 Jan 2027 | RT-02 resumes: "New Year, New Direction: From Ideas to Action" |
| Thu 11 Feb 2027 | No gathering listed as of 10 Dec 2026. Check again before posting |

## Adding another recurring task

1. Copy a template in `recurring/` and fill it in.
2. Add a row to the table above with the next ID (RT-03).
3. Add the event to `EVENTS` in `recurring/next_events.py`.
