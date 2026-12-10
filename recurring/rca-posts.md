# RT-04: ten ways to do Root Cause Analysis with AI

Source: [rca-posts.json](rca-posts.json). How these are written: [TECH_POST_SPEC.md](TECH_POST_SPEC.md). All go out on Thursdays at 8:30am London time.

## 1. RCA: The 5 Whys (Thu 17 Dec 2026)

```text
"The server crashed because it ran out of memory." That is not a root cause. That is only the first why.

RCA means Root Cause Analysis: finding out why something really failed, so it does not fail again. The simplest method is the 5 Whys. Keep asking until you reach something you can change.

The trap is stopping at the first comfortable answer. AI can help, if you tell it to push back.

🤖 Try this prompt:
"Here is our incident: [describe it]. Take me through the 5 Whys, one at a time. Ask for evidence at each step, and challenge me if I blame a person."

You bring the facts. AI brings the awkward questions.

Practise it with us: https://www.skool.com/delivery-pilot-8938/about

When was your first answer the wrong one? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 2. RCA: The fishbone diagram (Thu 7 Jan 2027)

```text
Most root cause meetings find the cause that the loudest person already believed in.

The fishbone diagram fixes that. Write the problem at the head, then draw a bone for each place a cause could hide: people, process, technology, data, environment, suppliers. Nobody gets to skip a bone.

AI is good at filling the bones you would forget.

🤖 Try this prompt:
"Our problem: [describe it]. Build a fishbone with six categories. Give three possible causes for each, and say what evidence would confirm it or rule it out."

Then cross out everything the evidence does not support. What is left deserves your time.

Build one with us: https://www.skool.com/delivery-pilot-8938/about

Which bone does your team always forget? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 3. RCA: Start with the timeline (Thu 14 Jan 2027)

```text
Do not ask why it broke yet. Ask what happened, in order.

Good root cause analysis starts with a timeline. When did it start? When did someone notice? What changed in between? The gap between those times often teaches you more than the failure itself.

Reading hours of logs and chat is slow. AI can draft the timeline in minutes.

🤖 Try this prompt:
"Build a timeline from these logs and messages. Use UTC. Quote the source line for each entry. Mark every gap longer than ten minutes."

Two rules: remove secrets and customer data first, and check each entry against its source. AI can invent a tidy story.

Learn it with us: https://www.skool.com/delivery-pilot-8938/about

How long does your team take to agree on what happened? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 4. RCA: What changed? (Thu 21 Jan 2027)

```text
It worked yesterday. So what changed?

That is one of the fastest questions in root cause analysis. Compare four things: where it fails and where it does not, when it started and when it was fine. The cause has to explain all four.

If your theory explains why London is down but not why Manchester is up, you do not have it yet.

🤖 Try this prompt:
"Here is what is failing and what is not: [list]. Here is everything that changed: [list]. Score each change on how well it explains both sides."

Deployments are the easy suspects. Ask about expired certificates, data and traffic too.

Sharpen this skill with us: https://www.skool.com/delivery-pilot-8938/about

What was the strangest change that broke something for you? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 5. RCA: The fault tree (Thu 28 Jan 2027)

```text
Some failures need two things to go wrong at once. The 5 Whys will miss them.

A fault tree catches them. Put the failure at the top and ask what could cause it. Then, for each branch: does it need this OR that, or this AND that? Keep going until you reach something you can check.

The ANDs matter most. Break one of them and the failure cannot happen that way again.

🤖 Try this prompt:
"Build a fault tree for: [failure]. Use AND and OR gates. Then list the smallest combinations that would cause it, and the cheapest one to prevent."

AI drafts the tree. Your engineers prune it.

Grow your skills with us: https://www.skool.com/delivery-pilot-8938/about

Have you seen two small faults make one big outage? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 6. RCA: Blameless by design (Thu 4 Feb 2027)

```text
"Human error" is not a root cause. It is where the real question starts.

If one tired person can take down production with one command, the problem is that the system let them. Ask what made the mistake easy, and why nothing caught it.

People hide the truth when they expect blame. No truth, no root cause.

🤖 Try this prompt:
"Rewrite this incident report without blame. Replace each name with a role. Wherever it blames a person, ask what the system made easy, unclear or impossible to see."

Run it on your last report. You may be surprised by how much blame was hiding in it.

Join a community where it is safe to share what broke: https://www.skool.com/delivery-pilot-8938/about

Does your team feel safe saying "that was me"? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 7. RCA: There is rarely just one cause (Thu 11 Feb 2027)

```text
The biggest myth about root cause analysis is in its name. There is rarely one root.

Picture slices of Swiss cheese. Each safeguard has holes. A disaster gets through when the holes line up: the missing test, the quiet alert, the rushed review. Close any one and you break the chain.

So stop hunting for the cause. Map the contributing factors.

🤖 Try this prompt:
"List every safeguard that could have stopped this incident: [describe it]. For each one, say whether it was missing, failed or was bypassed, and rank them by how cheap they are to fix."

Often the cheapest fix is not where everyone is looking.

Think it through with us: https://www.skool.com/delivery-pilot-8938/about

Which of your safeguards has the biggest hole? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 8. RCA: Prove yourself wrong (Thu 18 Feb 2027)

```text
The most dangerous moment in an outage is when someone says "I know what this is".

From then on, everyone looks for proof that they are right. Good root cause analysis does the opposite. Write down several theories and try to kill each one.

Whichever theory survives is the one to act on.

🤖 Try this prompt:
"Here are the symptoms: [list]. Give me five different explanations. For each one, name the quickest test that would prove it wrong. Do not tell me which you prefer."

That last line matters. An AI that picks a favourite will anchor you, just like a confident colleague.

Test your thinking with us: https://www.skool.com/delivery-pilot-8938/about

When were you certain, and wrong? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 9. RCA: When the AI is what failed (Thu 25 Feb 2027)

```text
Your AI agent gave a customer the wrong answer. "The model hallucinated" is not a root cause.

It is the new "human error". Walk the chain instead:

🔎 Retrieval: did it get the right documents?
📝 Prompt: was the instruction clear?
🔧 Tools: did a call fail without anyone noticing?
🧪 Evals: why did no test catch it?
👤 Oversight: who could have stopped it?

🤖 Try this prompt:
"Here is the full trace of a bad AI answer. Find the first step where it went wrong, quote it, and write a test that would have caught it."

Every failure becomes a test. That is how agents get better.

Learn to pilot them with us: https://www.skool.com/delivery-pilot-8938/about

Where do your AI systems break first? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```

## 10. RCA: Make the fix stick (Thu 4 Mar 2027)

```text
Your root cause analysis is worthless if the action says "be more careful".

Strong fixes change the system. Weak fixes ask people to remember. From strongest to weakest:

💪 Remove the hazard
🤖 Automate the check
🚧 Add a guardrail
🔔 Add an alert
📄 Write a document

Every action needs an owner, a date and a way to prove it worked.

🤖 Try this prompt:
"Here are our actions from an incident: [list]. Rate each one strong or weak. Rewrite the weak ones so they would work even if everyone forgot."

Then look at your last ten incidents together. The cause that keeps coming back is your roadmap.

Build fixes that last with us: https://www.skool.com/delivery-pilot-8938/about

What is the best fix you ever shipped? 👇

#RootCauseAnalysis #AI #DeliveryPilot
```
