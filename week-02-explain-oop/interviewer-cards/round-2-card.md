# Interviewer card: Round 2

[exhibits/exhibit_b_thermostat.py](../exhibits/exhibit_b_thermostat.py) · **Only open this if you're a panelist for Round 2.**

## Panelist 1: Concepts (no code on screen)

| Question | Listen for |
|---|---|
| Why would you start an attribute's name with an underscore? | **Say it:** it signals "internal, don't touch this directly." It's a convention; Python doesn't block access. **Show it:** an example, such as `self._balance` on a bank account, or a protected attribute in their project. **Why it:** other code goes through a method or property that can check the value first, so a wrong value can't break the object. |
| What does `@property` let you do? | **Say it:** run a method when someone reads an attribute, using attribute syntax (`home.temp`, no parentheses); with a `.setter`, you can check a value before saving it. **Show it:** an example, such as a `temp` property whose setter refuses values outside 50–90. **Why it:** you can validate and refuse bad values without changing how other code uses the attribute. |

**Concept hint (after two stalls):** "I'm giving you a hint: does the underscore stop anyone from changing it?" / "I'm giving you a hint: what runs when someone sets a property, like `thermostat.temp = 72`?"

## Panelist 2: Code, Exhibit B

| Question | A strong answer |
|---|---|
| What does this code do, and do you see a bug? | A thermostat that refuses temperatures outside 50–90 through a property setter. Bug: the setter sets `self.temp`, which calls itself. |
| Predict exactly what it prints. | **Nothing prints.** It crashes with a **`RecursionError`** when line 16 runs. |
| Which line causes the problem? | Line 13: `self.temp = value` calls the setter again, forever. |
| How would you fix it? | Line 13: `self._temp = value` (store in the underscore attribute the getter reads). |
| What test would prove your fix works? | Set `home.temp = 72` and check it prints `72`; then set `100` and check a `ValueError` is raised and `home.temp` is still `72`. |

## Hints (only after two stalls)

1. "I'm giving you a hint: what runs when line 13 sets `self.temp`?"
2. "I'm giving you a hint: which attribute does the getter read?"

## Check

`python3 exhibit_b_thermostat.py` ends with `RecursionError: maximum recursion depth exceeded`.
