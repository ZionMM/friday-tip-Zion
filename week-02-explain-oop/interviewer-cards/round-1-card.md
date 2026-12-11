# Interviewer card: Round 1

[exhibits/exhibit_a_playlist.py](../exhibits/exhibit_a_playlist.py) · **Only open this if you're a panelist for Round 1.**

## Panelist 1: Concepts (no code on screen)

| Question | Listen for |
|---|---|
| What does `__init__` do? | **Say it:** it runs once, automatically, when an object is created, and stores the starting values on `self`. **Show it:** an example, such as a `Book` class whose `__init__` sets `title` and `on_loan`, or a class from their project. **Why it:** every object starts with the attributes it needs, so other methods can rely on them. |
| What's the difference between a class attribute and an instance attribute? | **Say it:** a class attribute is defined in the class body and shared by every object; an instance attribute is set on `self` (usually in `__init__`) and each object has its own. **Show it:** an example: `songs = []` in the class body is shared by every playlist; `self.songs = []` in `__init__` gives each playlist its own. **Why it:** shared data on the class means one object's change shows up in all of them. |

**Concept hint (after two stalls):** "I'm giving you a hint: when does Python run `__init__`?" / "I'm giving you a hint: where does each one get created, on the class or on `self`?"

## Panelist 2: Code, Exhibit A

| Question | A strong answer |
|---|---|
| What does this code do, and do you see a bug? | Makes playlists that each hold a list of songs. Bug: `songs` is a class attribute (line 2), so every playlist shares one list. |
| Predict exactly what it prints. | **`1`**. Adding "Golden" to `road_trip` also shows up in `study`. The intended answer is 0. |
| Which line causes the problem? | Line 2: `songs = []` in the class body, not in `__init__`. |
| How would you fix it? | Delete line 2 and add `self.songs = []` inside `__init__`. |
| What test would prove your fix works? | Add a song to `road_trip`, then check `len(study.songs) == 0` and `len(road_trip.songs) == 1`. |

## Hints (only after two stalls)

1. "I'm giving you a hint: where is `songs` created, inside `__init__` or outside it?"
2. "I'm giving you a hint: how many lists exist after lines 10 and 11?"

## Check

`python3 exhibit_a_playlist.py` prints `1`.
