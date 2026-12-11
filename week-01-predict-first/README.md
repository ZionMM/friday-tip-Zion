# Week 1: Python Fundamentals Reasoning: Traces & Predicts

*Predict Before You Explain*

**Friday 12/4 · 60 minutes** · Slides: [Week01_Predict_Before_You_Explain.pdf](Week01_Predict_Before_You_Explain.pdf)

## Why this goal

On the Mod 1 assessment, reading code you hadn't seen was where most points slipped, and many of us needed several hints. The **Mod 2 assessment (Friday 12/18)** asks the same thing: read code you haven't seen, find the bug, predict what it does, and say how you'd test the fix.

## What Yoodli scores

**Python Fundamentals Reasoning** (the Mod 1 rubric) has six sub-goals. Today we practice the highlighted one.

| Sub-goal | What a 5 sounds like |
|---|---|
| Data, Types & Input | `input()` returns a string |
| Control Flow | Only the first true branch runs |
| Functions & Scope | No return gives back `None` |
| Lists & Dictionaries | Two names can share one list |
| Program Organization & Testing | pytest tests at the edges |
| **Traces & Predicts (today)** | **Exact output and errors, line by line** |

**Today's focus: Traces & Predicts**

| Score | What Yoodli hears |
|---|---|
| 1 | Explains only after being told the result, or guesses |
| 3 | Predicts the normal path but misses a crash or an edge case |
| 5 | Predicts the exact output, including crashes and error types, traces line by line and explains why |

On the Mod 2 assessment (12/18), this becomes **Finds Bugs, Predicts & Tests** inside OOP & System Design Reasoning: find the bug without a hint, and name a test that proves the fix.

This habit also moves two more goals on your assessment:
- **Answer Key** checks your predictions and fixes against the key.
- **Hints Needed** drops with every hint. Reasoning out loud when you're stuck saves hints.

## The framework: match your first move to the question

These are five moves, not a checklist. The interviewer's question tells you which one to lead with. A full answer often uses several.

| If they ask… | Lead with | What you say |
|---|---|---|
| "Explain this code to me" | **Read** | What the code is for, in one sentence, then the data structures it uses |
| "What does it print or return?" | **Predict** | "I expect ___": the exact output, including any error, then why |
| "Walk me through it" | **Trace** | Line by line, naming each value as it changes |
| "What's the bug here?" | **Find & fix** | The line, the cause and one fix |
| "How would you know it works?" | **Test** | "I'd run ___ and expect ___" |

Today's exhibits all ask for the output, so lead with **Predict**, then trace to back it up.

If your trace shows your prediction was wrong, say so and update it. That's a strong move.

**Stuck?** "Here's what I know… so my best guess is… next I'd check…" Interviewers often let you keep going instead of giving a hint.

## Today

All the code is in [exhibits/](exhibits/). Its README lists the files in the order we use them.

1. **Diagnose together:** [exhibits/class_diagnosis_teams.py](exhibits/class_diagnosis_teams.py)
2. **Whole class practice:** [exhibits/class_practice_checkout.py](exhibits/class_practice_checkout.py)
3. **Model round, whole class:** [exhibits/class_model_grade.py](exhibits/class_model_grade.py)
4. **Breakout rounds** in pairs or trios, using [feedback-checklist.md](feedback-checklist.md). The interviewer uses the [interviewer card](interviewer-cards/) for that round's exhibit, and opens only that one. One round = silent read, walk through, follow-ups, feedback, switch (about 6 minutes):

   | Round | Exhibit |
   |---|---|
   | 1 | [exhibits/exhibit_a_count_passing.py](exhibits/exhibit_a_count_passing.py) |
   | 2 | [exhibits/exhibit_b_tally.py](exhibits/exhibit_b_tally.py) |
   | Trios with time left | [exhibits/exhibit_c_lockers.py](exhibits/exhibit_c_lockers.py) |

   Switch roles every round. The candidate doesn't run the code until the round is over. Then run it together and fill in the `# Actual:` line.
5. **Share out** back in the main room.
6. **Reflect:** fill in [reflection.md](reflection.md).
7. **Playbook:** in [../my-interview-playbook.md](../my-interview-playbook.md), add today's framework in your own words ("Match your first move to the question"), two phrases that worked for you, and one thing that helps when you're stuck.
8. **Push** and submit your repo link in the LMS.

Missed today, or didn't get a partner? See [Missed a session or didn't get a partner?](../grading-rubric.md#missed-a-session-or-didnt-get-a-partner). Grading is on completion: see [grading-rubric.md](../grading-rubric.md).

## You've practiced this in TIP

| TIP session | Habit | Move |
|---|---|---|
| tip-1-1, tip-1-5 | `# Prediction / # Actual / # Explanation`; "If I try this, I expect… / That tells me…" | Predict |
| tip-1-5, tip-1-7, tip-1-8 | Trace tables and `# Rule:`; "Where was it last right?" | Trace |
| tip-1-6 string fluency | Reviewing a teammate's buggy helpers | Find & fix |
| tip-1-4 | Test the edges: one value just inside, one just outside | Test |
| tip-1-9 | "Hold on": what goes in, and what comes out | Read |

## Before Friday 12/18

- Take the **Mod 2 practice Yoodli** (Boro Bikes). It uses the same rules as the graded assessment.
