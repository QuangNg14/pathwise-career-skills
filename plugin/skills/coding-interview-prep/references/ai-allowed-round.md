# Rounds where AI tools are allowed

Some companies let candidates use an AI assistant in one round. Rules differ, so the first step is always to ask the recruiter: which tool, which model, may I bring my own editor, is there an existing codebase, and what is being graded? Using AI in a round that does not allow it is cheating; do not help with that.

## What usually gets judged

- Do they understand the problem before prompting?
- Do they give the assistant small, checkable pieces?
- Do they read what comes back, and catch what is wrong?
- Can they explain every line they keep?
- Do they test, or trust?

## A 60-minute rhythm

| Minutes | Do |
|---|---|
| 0 to 8 | Read the code or the prompt. Say the goal and the constraints out loud. No AI yet |
| 8 to 15 | Plan in 3 or 4 steps. Decide what to write by hand |
| 15 to 45 | One step at a time: ask, read, run, then move on |
| 45 to 55 | Break it with edge cases. Fix what fails |
| 55 to 60 | Say what you would do next and what you do not trust yet |

## Running the mock

1. Give a small existing program (40 to 80 lines, two or three functions) with one real bug and one missing feature. Check by hand that the bug is real. Do not reveal it.
2. Have them tell you what they would ask the assistant. Play the assistant: return code that is mostly right. In one of your answers include a believable mistake, such as a wrong boundary or a skipped empty case.
3. See whether they catch it. If they accept it, let them continue until a test fails, then ask how they would have found it sooner. Always reveal the planted mistake by the end.
4. Score with `scorecard.md`, reading "Testing" as "checks the assistant's work".

## Habits to fix

- Pasting the whole problem in as the first prompt.
- Accepting code they cannot explain.
- Fixing an error by pasting it back again and again without reading it.
- Going silent while the assistant works. Say what you expect to see.
