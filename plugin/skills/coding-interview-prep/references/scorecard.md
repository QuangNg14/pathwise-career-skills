# Mock scorecard

Score 1 to 4 in each row, with the moment that decided it. 3 means "would pass for this level". Do not add up a total or predict an offer.

| Area | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Understanding | Found the unclear detail and edge cases before coding | Asked something useful | Asked only when stuck | Solved a different problem |
| Approach | Compared two options and chose for a reason | Sound plan before coding | Plan appeared while coding | No plan |
| Code | Correct, clear names, easy to change | Correct after a small fix | Main case works, edges fail | Does not work |
| Testing | Traced own code with a breaking case | Traced the example | Tested only when asked | Said "done" |
| Communication | Easy to follow, took hints well | Mostly out loud | Long silences | Could not follow |

Feedback shape: what worked (one line), the one habit to fix (with the moment), what to practice next (one task with a time limit).

## Follow-ups that change the problem

- The input no longer fits in memory.
- The data arrives as a stream.
- Many queries arrive on the same data.
- Values can be negative, duplicated or missing.
- Return the items, not just the count.
- Two threads call this at once.

## Setting the difficulty

Start with something they can probably finish in the time, then adjust to what you see. If they finish early, change a constraint instead of starting a harder problem. With less experience, weigh clear thinking and working code most. With more, also expect them to raise trade-offs themselves and write code a teammate could maintain.

## Deep-dive questions by what is on the resume

| On the resume | Ask |
|---|---|
| A database | Which query was slowest, and how did you find out? What does the index cost you? |
| A cache | What happens when it is stale? What happens when it is down? |
| A queue | What if a message arrives twice? |
| An API | How do you handle a retry? How do you change it without breaking callers? |
| A front end | What re-renders, and why? Where does the state live? |
| A model | What was the baseline? How did you split the data? Where does it fail? |
| Containers or CI | What fails first when a deploy goes wrong, and how do you roll back? |
| An AI feature | How do you know the answers are good? What happens when the model is wrong? |
