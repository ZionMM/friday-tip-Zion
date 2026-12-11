# Interviewer card: Gym example action (in code)

[exhibits/fallback_gym_checkin.py](../exhibits/fallback_gym_checkin.py) · **Only open this if you're the interviewer on the gym example.**

**Question:** "Walk me through what happens when Ana checks in."

## Listen for

| Step | A strong answer |
|---|---|
| Trigger | Line 21: `gym.check_in("Ana")` |
| Object | The `Gym`, because it owns the members dictionary |
| Method | `check_in` looks Ana up with `self.members.get(name)` (line 11) |
| Check | Lines 12–15: she's a member and has visits left. Otherwise a `ValueError` is raised and nothing changes |
| State change | Line 16: `visits_left` drops from 3 to 2. Line 17 returns the member, and line 21 prints `2` |

## Hints (only after two stalls)

1. "I'm giving you a hint: what has to be true before line 16 runs?"
2. "I'm giving you a hint: what's different about Ana after line 16?"

## Check

`python3 fallback_gym_checkin.py` prints `2`.
