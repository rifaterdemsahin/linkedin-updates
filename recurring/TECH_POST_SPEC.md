# Spec: RT-04, writing a LinkedIn post about tech

## Goal

Teach one useful technical idea in under a minute, show how AI helps with it, and lead readers to the [Delivery Pilot community](https://www.skool.com/delivery-pilot-8938/about). First series: ten ways to do Root Cause Analysis (RCA) with AI.

## When

Thursdays, 8:30am London time, if nothing else is scheduled that day. One post a day at most, across all tasks.

## Shape of a post

| Part | What it does | Length |
| :--- | :--- | :--- |
| 1. Hook | A claim, a quote or a mistake the reader recognises | 1 or 2 short sentences |
| 2. Idea | One method, in plain words. Spell out an acronym the first time | 2 to 4 sentences |
| 3. AI | Where AI helps, and where it can mislead | 1 or 2 sentences |
| 4. Prompt | "🤖 Try this prompt:" and one that works when pasted | 1 to 3 sentences |
| 5. Community | One line, then the Skool link | 1 line |
| 6. Question | Something a reader can answer from experience | 1 sentence |
| 7. Hashtags | Three: the topic, #AI, #DeliveryPilot | 1 line |

The first two lines must work alone, because LinkedIn hides the rest behind "more". Keep the whole post under 1,200 characters.

## Rules

- One idea per post. A second idea is a second post.
- Plain words first, jargon second. Explain it to a colleague in another team.
- Every prompt has a [placeholder] and asks for evidence, a test or a challenge. No "act as an expert".
- AI assists and people decide. Never claim that AI finds the root cause by itself.
- If a prompt takes logs or documents, tell people to remove secrets and customer data first.
- No client names, real incidents, or anything from cleared work.
- No statistics without a source linked in the post. No invented stories.
- The Skool link is always there, and it is the only link.

## Making a series

1. Pick one topic and list at least ten angles: methods, mistakes, tools, people, and how it applies to AI itself.
2. Give each angle its own hook. No two posts in a series open the same way.
3. Order them from easiest to hardest. End on what to do next.

## Procedure

1. Write the series as a JSON file in `recurring/`, like [rca-posts.json](rca-posts.json), with status `to schedule`.
2. Check each post against the rules above.
3. Get Erdem's approval to schedule.
4. Schedule in LinkedIn, steps 1 to 8 of [SPEC.md](SPEC.md).
5. Set the status to `scheduled`, run `python3 recurring/build_schedule.py`, and commit.

## Done when

The Scheduled tab shows every post on its date, and [the schedule page](https://rifaterdemsahin.github.io/linkedin-updates/schedule.html) matches.
