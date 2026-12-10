# Spec: RT-03, Skool board posts on LinkedIn

## Goal

Bring Erdem's LinkedIn network to the [Delivery Pilot Skool board](https://www.skool.com/delivery-pilot-8938) by sharing one board post at a time, with a message that motivates people to start or ship something.

## When posts go out

- 8:30am London time, on an **empty date**: a day with nothing in LinkedIn's Scheduled tab.
- Tuesdays and Fridays belong to RT-02 and RT-01, so RT-03 uses Mondays and Wednesdays.
- At most one post a day across all tasks. Thursdays belong to RT-04, so a full week is five posts.
- Time-limited news goes first, before its deadline.
- LinkedIn accepts dates about three months ahead. See [SPEC.md](SPEC.md).

## Choosing board posts

Pick, in this order:

1. A member's win or launch (a certification, a tool, a prize).
2. A lesson people can use without joining.
3. An invitation to start something (a track, a challenge, a promise).

Do not pick:

- Posts about event dates. RT-01 and RT-02 cover those.
- Introductions, questions to Erdem, and personal details members shared with the group.
- Posts showing account IDs, security clearance or private documents.
- Unfinished posts (placeholders, leftover drafting notes).
- News that will be stale by the date.

## Writing the post

1. Open with one line that makes someone stop. No "Excited to share".
2. Say what happened or what they will learn, in two or three short lines.
3. One line of motivation, tied to the story.
4. The Skool link on its own line. It is the only link, so it becomes the preview card.
5. A question they can answer in one sentence.
6. Three hashtags, the last one #DeliveryPilot.

Rules:

- Only state what the board post says. No invented results, and no income promises.
- Name a member only for work they posted on the board themselves or a win already celebrated there. Their name links to nothing unless they ask to be tagged.
- If a member asks to be left out, delete the scheduled post that day.

## Procedure

1. Read the board and choose posts by the rules above.
2. Check LinkedIn's Scheduled tab for empty dates.
3. Add each post to [skool-posts.json](skool-posts.json) with status `awaiting approval`. The [tasks page](https://rifaterdemsahin.github.io/linkedin-updates/recurring-tasks.html) shows it automatically.
4. Erdem approves the text and dates.
5. Schedule in LinkedIn, steps 1 to 8 of [SPEC.md](SPEC.md). Read "Posting at..." before every Confirm.
6. Change the status to `scheduled`, then `posted`.

## Done when

Every post in the JSON file is in LinkedIn's Scheduled tab on the same date, and the count matches.
