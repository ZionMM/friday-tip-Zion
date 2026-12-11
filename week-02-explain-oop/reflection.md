# Week 2 Reflection: OOP & System Design Reasoning: Explain Concepts and Code

**Name:** Zion M
**Date:** Friday 12/11
**Panel partners, first names:** Javon

Most of this gets done in class. Finish it before Monday 12/14.

## 1. The goal in my own words

On Tuesday's Yoodli, Part A asks you to explain concepts. In one or two sentences, what does a 5 sound like?

> A 5 sounds like explaining a concept clearly in my own words, showing a specific example, and explaining why it matters or what breaks without it.

## 2. My round as the candidate

| | |
|---|---|
| Round (1, 2 or 3) |2|
| Concept question I answered best, and my **Show it** example |The question was "Predict exactly what it prints." - I predicted that `home.temp = 72` would repeatedly call the `temp` setter and raise an error before `print(home.temp)` ran.|
| Concept question I struggled with | |
| Exhibit: what I predicted, before running it | I predicted that `home.temp = 72` would keep calling the `temp` setter and raise an error before `print(home.temp)` ran.|
| What it actually printed | |
| The bug: which line, and why |`self.temp = value` in the setter calls the same setter again instead of storing the value.|
| My fix and the test I'd run | Change it to `self._temp = value`. Test that setting `home.temp = 72` prints `72`, and that a value outside 50–90 raises `ValueError`.|
| Hints I needed |None|

## 3. Redo one concept

Pick the concept question you struggled with and answer it again, in writing, with all three steps.

- **Say it:**
- **Show it** (an example; from your project if you can):
- **Why it:**

## 4. Feedback I received

Write down the glow and grow you got from your panelists. They used the [feedback checklist](feedback-checklist.md#panelist-checklist).

- **Glow** (You were strongest when…): You were strongest when you grouped what the Thermostat code did, identified the recursive setter bug, and explained how to fix it.
- **Grow** (Next time, try…): No glow given.

## 5. Feedback I gave

Use the [feedback checklist](feedback-checklist.md#giving-feedback) to name the behavior, not the person.

One glow or grow I gave a classmate, and which move it was about (Say it, Show it, Why it, Predict or Find & fix):

> I said Javon caught that the playlist’s `songs` list was shared between instances. My grow was to finish by naming the fix: put `self.songs = []` inside `__init__` so each playlist gets its own list.

## 6. Self-check

How did you score your concept answers at the start of the session, and at the end?

| Score | What it sounds like |
|---|---|
| 1 | Recites a memorized phrase or can't say it |
| 3 | Gives a correct definition, but no example and no reason it matters |
| 5 | Says it in their own words, gives an example, and says what breaks without it |

**At the start (1, 3 or 5):** 3
**At the end (1, 3 or 5):** 3
**What changed, or what's next:** I got practice explaining the Thermostat bug and fix out loud. Next, I want to use **Say it, Show it, Why it** when answering concept questions, especially adding a specific example and why it matters.
