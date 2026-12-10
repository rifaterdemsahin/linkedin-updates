# Spec: recurring LinkedIn event posts

## Goal

Every week, tell Erdem's LinkedIn network (30,560 followers on 10 Dec 2026) about the Sunday Cohort and the Thursday meetup, with correct dates and a link that works for people outside the community.

## Why this needs a routine

LinkedIn can schedule a post for a later date but has no "repeat weekly" option, so each post is scheduled separately. It also rejects dates more than about three months ahead: on 10 Dec 2026 it took 9 March and refused 12 March. A refused date **silently resets to today**, so always read the "Posting at..." line before confirming.

Posts can be queued in bulk up to that limit. Erdem approved a run through 17 April 2027; see the [post log](POST_LOG.md) for what is queued. After a bulk run the weekly job is only to check that queued events are still on, and delete any that are cancelled.

## Procedure

### 1. Get dates and links

```bash
python3 recurring/next_events.py 1               # next week
python3 recurring/next_events.py 4 2026-12-10    # four weeks from a date
```

A Skool event link has two parts:

- `eid` is the event series and never changes.
- `eoid` is the start of that week's event as a UTC Unix timestamp. Example: `1797168600` is Sun 13 Dec 2026, 13:30 London.

A link with last week's `eoid` opens last week's event, so always use a fresh one.

### 2. Check the event is on

- **RT-01:** open the link and check the date, time and topic.
- **RT-02:** check the [Venture Café London listing](https://community.venturecafelondon.org/?lang=en). It is their event, so their listing wins over the Skool calendar. If the date is missing, skip the week.

### 3. Write the post

Fill in the template. Rotate the opening line so two weeks running never start the same way.

Rules:

- Write **Venture Café London**, not "Venture Coffee".
- Always include the [Skool About page](https://www.skool.com/delivery-pilot-8938/about). Logged-out visitors see no event details on the Skool calendar link.
- Never publish the `skool.com/live/...` call link. It stays inside the community.
- Say the Sunday call is recorded.
- Do not describe the venue as a company's headquarters, or imply Venture Café, ARIA or Anthropic run or endorse the meetup.
- Only say Erdem will be there if he has confirmed that week.
- At most three hashtags.

### 4. Get approval

Erdem approves the final text and time before anything is scheduled. An agent never posts or schedules without that.

### 5. Schedule on LinkedIn

1. Open <https://www.linkedin.com/feed/?shareActive=true>. The composer opens.
2. Check it says **Erdem Sahin** (not a company page) and **Post to Anyone**.
3. Click on the "Share your thoughts" line itself (the blank space below it does not take focus) and paste the text. Add the event image with the picture icon if wanted.
4. Click the **clock icon** beside Post.
5. Set the date and time. The date box is **month/day/year**: 11 December is `12/11/2026`.
6. Read the "Posting at..." line to confirm, then click **Confirm**.
7. Click **Schedule**.
8. Reopen the clock icon and check the post under the **Scheduled** tab.

All steps were run on 10 Dec 2026. To post immediately, skip steps 4–8 and click **Post**.

### 6. Log it

Add a row to [POST_LOG.md](POST_LOG.md), then run `python3 recurring/build_schedule.py` to refresh the [schedule](../SCHEDULE.md) and its [page](https://rifaterdemsahin.github.io/linkedin-updates/schedule.html). One post per event per week: if that date already has a row, stop.

## When something goes wrong

| Problem | Do this |
| :--- | :--- |
| LinkedIn asks for a sign-in | Stop. Erdem signs in himself |
| Event cancelled after scheduling | Clock icon → Scheduled tab → delete the post |
| Event cancelled after posting | Edit the post to say so, and comment |
| Missed the slot | Post any time up to the morning of the event, or skip |

## Done when

- Both posts are in LinkedIn's Scheduled tab (or a skip is logged) by Monday evening.
- Date, time and link match the live event.
- The post log has a row for each.
