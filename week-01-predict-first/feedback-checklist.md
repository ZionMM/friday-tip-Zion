# Week 1 Feedback Checklist

## Roles (switch every round)

You'll be in a pair or a trio. Two rounds: Exhibit A, then Exhibit B. Trios with time left do a third round with Exhibit C.

| Role | Your job |
|---|---|
| **Candidate** | Answer the question asked, leading with the move it calls for (for "What does it print?", predict first). Don't run the code. |
| **Interviewer** | Open the [interviewer card](interviewer-cards/) for your exhibit (expected output, bug, hints). Ask the questions below one at a time and wait for the full answer. Give a hint only after two stalls, and say so: "I'm giving you a hint: …" Interviewers note how much support you need, and the goal is to need none. |
| **Observer (trios)** | Keep time (about 6 minutes), tick the checklist, then give one glow and one grow. |
| **In a pair** | The interviewer also keeps time, ticks the checklist and gives the glow and grow. |

## Interviewer's questions (in order, one at a time)

1. "What does this code do?"
2. "Predict exactly what it prints."
3. "Walk me through it line by line."
4. "Which line causes the problem?"
5. "How would you fix it?"
6. "What test would prove your fix works?"

These are follow-ups, not hints. A hint gives information that points toward the answer. A good hint points to a line or a value, never the answer: "I'm giving you a hint: what does that variable hold after the first pass?"

## Hints by exhibit (only after two stalls)

Give Hint 1 first. If they're still stuck, give Hint 2. Say it out loud every time and tally it below.

| Exhibit | Hint 1 | Hint 2 |
|---|---|---|
| A: `count_passing` | "I'm giving you a hint: what is `i` on the first pass of the loop?" | "I'm giving you a hint: does a score of exactly 70 pass when the cutoff is 70?" |
| B: `tally` | "I'm giving you a hint: what does the dictionary look like after the loop?" | "I'm giving you a hint: are `'ben'` and `'Ben'` the same key?" |
| C: `Locker` | "I'm giving you a hint: how many times does the loop body run before the function returns?" | "I'm giving you a hint: what does `return` do when it runs inside a loop?" |

## Observer checklist

- [ ] Said what the code is for in one sentence
- [ ] Said "I expect ___" before walking through the lines
- [ ] Gave the exact output, including any error type
- [ ] Traced line by line, naming values
- [ ] Named the bug's line and cause
- [ ] Gave a fix and a test that proves it
- [ ] Needed no hint, or reasoned out loud when stuck

**Hints given:** ___

## Giving feedback

- **Glow:** "You were strongest when you ___."
- **Grow:** "Next time, try ___."
- Point to a move (Read, Predict, Trace, Find & fix or Test) and quote their words when you can.
- Name the behavior, not the person.
