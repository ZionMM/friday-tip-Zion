# Week 2 Feedback Checklist: Panel Interview

## Roles (switch every round)

**3 per room.** Assign roles A to Z by first name: the first person is the Round 1 candidate, the second is Panelist 1, the third is Panelist 2. Rotate each round so everyone is the candidate once. In a pair: one interviewer plays both panelists; do two rounds, then Exhibit C if there's time.

The questions and exhibits are also in the [deck PDF](Week02_Explain_OOP_Out_Loud.pdf).

| Role | Your job |
|---|---|
| **Candidate** | Answer the question asked, starting with the move it calls for. For a concept: Say it, Show it (an example), Why it. For code: read, predict, find the bug. Don't run the code. |
| **Panelist 1: Concepts** | Ask the round's two concept questions (below), one at a time, with no code on screen. Give a hint only after two stalls, and say so: "I'm giving you a hint: …" |
| **Panelist 2: Code** | Open the [interviewer card](interviewer-cards/) for the round's exhibit. Ask the code follow-ups one at a time. Same hint rule. Keep time (about 7 minutes). |
| **In a pair** | The interviewer plays both panelists and gives the glow and the grow. |

## One round

1. **Concepts:** Panelist 1 asks two concept questions. No code on screen (this is Part A).
2. **Silent read:** everyone reads the exhibit; the candidate says "Give me a few moments while I read the code…"
3. **Code:** Panelist 2 asks the follow-ups.
4. **Feedback:** Panelist 1 gives one glow, Panelist 2 gives one grow.
5. **Switch:** new candidate, next exhibit.

## Panelist 1: Concept questions (no code on screen)

| Round | Question 1 | Question 2 |
|---|---|---|
| 1 | What does `__init__` do? | What's the difference between a class attribute and an instance attribute? |
| 2 | Why would you start an attribute's name with an underscore? | What does `@property` let you do? |
| 3 | What does `super().__init__()` do in a subclass? | What is polymorphism? |

A strong answer has all three: **Say it** (own words), **Show it** (an example; from their project if they have one), **Why it** (what it does for you, or what breaks without it). Listen-fors are on each [interviewer card](interviewer-cards/).

## Panelist 2: Code follow-ups (in order, one at a time)

1. "Tell me what this code does, and whether you see a bug."
2. "Predict exactly what it prints."
3. "Which line causes the problem?"
4. "How would you fix it?"
5. "What test would prove your fix works?"

These are follow-ups, not hints. A hint points to a line or a value, never the answer.

## Hints (only after two stalls)

| Exhibit | Hint 1 | Hint 2 |
|---|---|---|
| A: `Playlist` | "I'm giving you a hint: where is `songs` created, inside `__init__` or outside it?" | "I'm giving you a hint: how many lists exist after lines 10 and 11?" |
| B: `Thermostat` | "I'm giving you a hint: what runs when line 13 sets `self.temp`?" | "I'm giving you a hint: which attribute does the getter read?" |
| C: `Ticket` | "I'm giving you a hint: which `price` method runs for the student ticket?" | "I'm giving you a hint: compare the method names in each class." |

## Panelist checklist

**Panelist 1 (concepts)**
- [ ] Said it in their own words, not only a memorized phrase
- [ ] Gave an example
- [ ] Said why it matters, or what breaks without it

**Panelist 2 (code)**
- [ ] Said "I expect ___" before walking through the lines
- [ ] Gave the exact output, including any error type
- [ ] Named the bug's line, gave a fix and a test

**Both**
- [ ] Needed no hint, or reasoned out loud when stuck

**Hints given:** ___

## Giving feedback

- **Glow:** "You were strongest when you ___."
- **Grow:** "Next time, try ___."
- Point to a move (Say it, Show it, Why it, Predict, Find & fix) and quote their words when you can.
- Name the behavior, not the person.
