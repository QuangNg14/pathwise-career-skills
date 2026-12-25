# System design rounds

## A 45-minute shape

| Minutes | Do | Say out loud |
|---|---|---|
| 0 to 6 | Two or three features. Who uses it, how much, how fast, what must never be wrong | "I will leave out X unless you want it" |
| 6 to 10 | One or two estimates that affect a choice | "So one database can hold this" |
| 10 to 20 | The simplest design that works, and the path of one request through it | "Here is a write, here is a read" |
| 20 to 28 | Data: what you store, how you look it up | "The main query is by user, newest first" |
| 28 to 40 | Go deep on the hardest part | "This is where it breaks first" |
| 40 to 45 | What you gave up and what you would watch | "I chose X, and the cost is Y" |

## Start small

One service, one database, one path. Add a part only when you can name the problem it fixes.

| Part | Fixes | Costs |
|---|---|---|
| Cache | The same reads again and again | Stale data, one more thing that fails |
| Read copies | Too many reads for one database | Reads can lag behind writes |
| Queue | Slow or bursty work in the request | Work can run twice, so make it safe to repeat |
| Splitting data | Too much for one machine | Queries across parts get hard |
| Content network | Users far away, large files | Clearing old copies |
| Search index | Finding by words | Keeping it in step with the database |

## Estimating

- Requests per second = requests per day / 86,400. Assume a peak several times higher, and say it is an assumption.
- Storage = items per day x size x days kept.
- 1 million requests a day is about 12 a second on average. That is a small system.

## Pushes to be ready for

- The database is down for five minutes. What does the user see?
- A client sends the same request twice.
- One user is a thousand times busier than the rest.
- Two people edit the same thing.
- How do you find out it is broken before the users tell you?

## When a model is part of the system

- What happens when its answer is wrong, slow or missing?
- How is quality measured before and after a change?
- What does a request cost, and what is the limit per user?
- Which text is trusted, and which came from outside?

## Good practice prompts

Link shortener, notification sender, file sharing, chat, a news feed, ticket booking, ride matching, a leaderboard, a rate limiter, a help desk assistant that answers from company documents.
