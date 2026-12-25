# Class design rounds

## A 45-minute shape

| Minutes | Do | Common slip |
|---|---|---|
| 0 to 5 | Ask what it must do, what is out of scope, one user or many | Starting to code |
| 5 to 12 | List the things and what each one is responsible for | One class that does everything |
| 12 to 35 | Write the core classes and one complete path that works | Ten empty classes |
| 35 to 45 | Walk through a case, then extend it | Never running through it |

## Judging a design

- Each class has one job you can say in a sentence.
- Outside code cannot put an object into a broken state.
- Adding a new type (vehicle, payment, discount) means adding code, not editing five places.
- Rules that change often sit apart from data that does not.
- Failure is handled: full, missing, already used, not allowed.

## Patterns, only when they earn it

| Need | Pattern | The question that follows |
|---|---|---|
| Swap a rule, such as pricing | Strategy | Who picks the rule? |
| Behavior depends on a stage | State | What are the illegal moves? |
| Tell others when something changes | Observer | What if one listener fails? |
| Build one of several types | Factory | Is a plain constructor enough? |
| Undo or queue actions | Command | What does undo need to remember? |

Naming a pattern with no need for it counts against you. A plain function is often the better answer.

## Good practice prompts

Library loans, a lift, a vending machine, a parking lot, a card game, a meeting room calendar, a notification sender with several channels, an in-memory cache with a size limit, a split-the-bill app.

## Pushes

- Two people take the last one at the same moment. What happens?
- The price depends on the day. What changes?
- It must survive a restart. What do you save?
- How would you test this without waiting an hour?
