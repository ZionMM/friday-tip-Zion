# Interviewer card: Exhibit B

[exhibits/exhibit_b_tally.py](../exhibits/exhibit_b_tally.py) · **Only open this if you're the interviewer for Exhibit B.**

## Listen for

| Question | A strong answer |
|---|---|
| What does this code do? | Counts votes per name in a dictionary, cleaning up each name first |
| Predict exactly what it prints. | **`1`**. The intended answer is 2. No crash: it's a silent wrong answer. |
| Walk me through it line by line. | The dictionary ends as `{'Ana': 2, 'ben': 1, 'Ben': 1}`. `"ben "` becomes `"ben"`, which is a different key from `"Ben"`. |
| Which line causes the problem? | Line 4: `strip()` removes the space but not the case difference. |
| How would you fix it? | `name = vote.strip().title()` (or `.lower()`, then look up `result["ben"]`) |
| What test would prove your fix works? | `tally(["ben ", "Ben"]) == {"Ben": 2}` |

## Hints (only after two stalls)

1. "I'm giving you a hint: what does the dictionary look like after the loop?"
2. "I'm giving you a hint: are `'ben'` and `'Ben'` the same key?"

## Check

`python3 exhibit_b_tally.py` prints `1`.
