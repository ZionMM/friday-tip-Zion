# Interviewer card: Exhibit A

[exhibits/exhibit_a_count_passing.py](../exhibits/exhibit_a_count_passing.py) · **Only open this if you're the interviewer for Exhibit A.**

## Listen for

| Question | A strong answer |
|---|---|
| What does this code do? | Counts how many scores pass the cutoff, using a loop over a list of numbers |
| Predict exactly what it prints. | **`2`**. The intended answer is 3 (70, 85 and 90 should pass at a cutoff of 70). |
| Walk me through it line by line. | `i` starts at 1, so 70 is never checked. 85 → count 1, 65 → no, 90 → count 2. |
| Which line causes the problem? | **Two bugs.** Line 3: `range(1, ...)` skips the first score. Line 4: `>` leaves out a score equal to the cutoff. Fixing only one still prints 2. |
| How would you fix it? | `for score in scores:` and `if score >= cutoff:` (or `range(len(scores))` with `>=`) |
| What test would prove your fix works? | The same call returns 3. Edges: `count_passing([70], 70) == 1` and `count_passing([], 70) == 0`. |

## Hints (only after two stalls)

1. "I'm giving you a hint: what is `i` on the first pass of the loop?"
2. "I'm giving you a hint: does a score of exactly 70 pass when the cutoff is 70?"

## Check

`python3 exhibit_a_count_passing.py` prints `2`.
