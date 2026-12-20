# Monday OA checklist (Codility) — read this before you start

## Before the test (10 min)
- Water, charger, quiet room, stable internet. Close other tabs/apps.
- Read [REVISION.md](REVISION.md) once. No new problems today.
- Breathe. Two tasks, plenty of time. Correctness first.

## For EVERY task, in this order
1. **Read the input / output and the examples first**, then the story. Turn the story into a picture
   (arrows, boxes) if it's confusing. (Fish lesson.)
2. **Read the "Assume that" box line by line.** It tells you: min/max sizes, negatives, empty input,
   "non-decreasing" (= sorted!), the value ranges.
3. **Solve one example BY HAND.** Write the steps in plain English → that's the approach.
4. **Write 3 edge cases** (start / during / end):
   - start: smallest input (1 element, minimum N)
   - during: negatives, zeros, duplicates, all equal; `pop()`/`[-1]` on an empty stack; `i+1` out of range
   - end: leftovers after the loop; a `return` after the loop
5. **Code the simplest correct version first** (brute force is fine if N is small, or if they say
   "focus on correctness").
6. **Run their example + YOUR edge cases** in Codility's test box (exact input format!).
7. Faster version only if there's time and N is large (≥ 10⁵).

## Traps I've actually hit
- `continue` vs `break` in a while → infinite loop (Fish)
- forgot `left += 1` in a shrinking while → infinite loop (#424)
- comparing **indexes** instead of **values** (#11)
- looping over the wrong variable (`for x in stack` instead of `for x in s`) → `None` (#20)
- `best = 0` when every value can be negative → start from the first value or `float('-inf')`
- `%` brackets: `(i + k) % n`; `% 0` on an empty list crashes
- the same number used for two things (H-Index): split the sentence into two checks
- the example passes but the code is wrong (Fish: 1/6 tests) → **always run my own edge cases**

## Before submitting
- The code in **Codility's editor** is my final version (not a local copy).
- Remove debug prints (or leave them; stdout is allowed, but keep it tidy).
- Re-read the question once: am I returning exactly what they ask (a count? an index? a value?)

## If stuck for 15 minutes
- Submit the correct brute force, move to the other task, come back later.
- Partial marks > zero. One calm correct task > two panicked broken ones.
