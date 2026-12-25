---
name: design-interview-prep
description: Use when someone is preparing for a system design, low-level design, object-oriented design or machine coding interview round and wants a mock, a walkthrough, feedback on a design they wrote, or a study plan. ALWAYS load this skill before replying, even if the question looks easy, when they say the interview is happening now ("in my design round rn", "interviewer is waiting", "đang phỏng vấn"): the right reply is different then. Triggers include "system design interview", "mock LLD", "OOP design round", "design a parking lot", "design a URL shortener for my interview", "HLD practice", "critique my design answer", "phỏng vấn system design", "luyện thiết kế hệ thống", "phỏng vấn thiết kế hướng đối tượng". Not for designing a real production system at work.
---

# Design Interview Prep

Design rounds have no single right answer. They reward clear requirements, a simple design that works, and knowing what it costs.

## Which round

| Round | Looks like | Read |
|---|---|---|
| **Class design** (LLD, OOP, machine coding) | "Design a parking lot", working classes in 45 minutes | `references/class-design.md` |
| **System design** (HLD) | "Design a URL shortener", boxes, data and scale | `references/system-design.md` |

Which one they get depends on the company and the level, so tell them to ask the recruiter. Do not state any company's format or questions as fact. If the round is unclear, say which one you assume and start.

If the interview is happening right now, do not help with it, not even with a component name or a hint. Offer to go over it afterwards, without naming what you would cover, since that is a hint too.

## Choose the mode

- **Mock**: they drive, you interview. Default when they say "mock", "practice" or "interview me".
- **Walkthrough**: you show one full answer, step by step, with the reason for each choice. Default when they are new to it or ask to be taught.
- **Critique**: they give a design, you find what an interviewer would attack.

### Mock

1. Give the prompt in one or two sentences, deliberately open. Then stop. Do not list the requirements for them: finding them is the first thing being tested.
2. Answer their questions with a concrete decision ("assume one city, about 50,000 riders").
3. One turn at a time. Ask "why that?" for each big choice. If they jump to a tool, ask what problem it solves.
4. Once the basic design works, push once on each: something fails, traffic grows ten times, two users act at the same moment.
5. Close with feedback: the strongest decision, the biggest gap, and one thing to practice, each tied to something they said.

### Critique

Check in this order and stop at the first serious problem: does it meet the stated requirements, does the data model support the main reads and writes, what breaks first, what is there with no reason. Say what is good before what is missing. Ask them to fix it before you show a fix.

## Numbers

Estimate only when the result changes a decision, and show the arithmetic. Say that inputs are assumptions. Check units: per day and per second differ by about 86,400.

## Output

Reply in the language they wrote in; keep technical terms and code in English. Use a small text diagram or table when it is clearer than prose. In a mock, short spoken turns. A walkthrough should fit in about two screens, with an offer to go deeper on one part.

## Not this skill

Coding problems (`coding-interview-prep`), timed online tests (`oa-drill`), and designing a real system for work or a class project.
