# Drill reference

## Platform habits (usual, not guaranteed; the invite decides)

| Platform | Habit to train |
|---|---|
| CodeSignal | Several questions under one clock, rising difficulty. Bank the easy ones quickly. |
| HackerRank | Hidden tests and your own input parsing. Test edge cases before submitting. |
| Codility | Correctness and performance scored separately. Check large inputs. |
| Live shared editor | Talk while coding; you may not be able to run code. |

Some assessments are one program that grows as you go, with each part building on the last. For those, practice writing code that is easy to extend.

## Hidden test checklist

1. Read the constraints first. Does your complexity fit the largest n?
2. Empty input, one element, all equal, already sorted, reversed.
3. Negatives, zero, duplicates, maximum values (overflow outside Python).
4. Off by one at both ends; inclusive or exclusive ranges.
5. Input format: extra spaces, multiple lines, the first line being a count.
6. Output format: exact order, type and rounding the statement asks for.
7. State left over between test cases.

Write three tests of your own before submitting: smallest, largest, and strangest.

## Error log

| Date | Problem | What broke | Rule for next time | Re-solve on |
|---|---|---|---|---|

Re-solve after 1 day and again after 3 days, from a blank file.

## Worked drill (sliding window)

> **Cafeteria queue** (20 minutes)
> You get `waits`, the minutes each person waited, in queue order, and a limit `L`. Return the length of the longest run of consecutive people whose total wait is at most `L`.
> `waits = [2, 1, 3, 2, 4], L = 6` returns `3`. `waits = [7], L = 6` returns `0`.
> Constraints: `1 <= len(waits) <= 200000`, `0 <= waits[i] <= 10000`, `0 <= L <= 10**9`.
> Send your code and its time complexity.

Nothing else follows the problem. The hint, if asked for: "What can you remove from the front when the total gets too big?"
