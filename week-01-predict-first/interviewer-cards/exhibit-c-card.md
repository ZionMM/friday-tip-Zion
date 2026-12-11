# Interviewer card: Exhibit C

[exhibits/exhibit_c_lockers.py](../exhibits/exhibit_c_lockers.py) · **Only open this if you're the interviewer for Exhibit C.**

## Listen for

| Question | A strong answer |
|---|---|
| What does this code do? | A `Locker` class that opens with the right code, and a function meant to open every locker in a list |
| Predict exactly what it prints. | **`True`**, then **`False`** |
| Walk me through it line by line. | The loop's first pass calls `open` on locker 1, which returns `True`, and `return` ends `open_all` right there. Locker 2 never opens, so its `is_open` is still `False`. |
| Which line causes the problem? | Line 13: `return` inside the loop ends the function after the first locker. |
| How would you fix it? | Open every locker in the loop, then return after the loop (for example, collect the results and return `all(results)`). |
| What test would prove your fix works? | After `open_all(lockers, "1234")`, every `locker.is_open` is `True`. A wrong code opens none. |

## Hints (only after two stalls)

1. "I'm giving you a hint: how many times does the loop body run before the function returns?"
2. "I'm giving you a hint: what does `return` do when it runs inside a loop?"

## Check

`python3 exhibit_c_lockers.py` prints `True`, then `False`.
