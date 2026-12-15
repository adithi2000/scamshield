# Pattern: Hashing (hashmap / hash set)

> General Big-O, testing habits and the problem log are in `dsa_patterns.md`.

---

## 1. Pattern: Hashing — "have I seen it before?" ⭐

**When to use it:** the brute force compares **every pair** (nested loop, O(n²)),
and the question is really *"does some earlier element match the current one?"*

**The trick:** while walking the list **once**, store what you've seen in a dict or set,
so each "have I seen…?" check is O(1) instead of a whole extra loop.

### Template (pseudocode)
```
seen = empty set / dict
for each element (and its index):
    if <the thing I'm looking for> is in seen:
        return the answer          # early exit
    put the current element into seen
return "not found"
```

### Dict or set?
| I need to remember… | Use | Example |
|---|---|---|
| only **whether** I've seen it | **set** | Contains Duplicate |
| something **about** it (index, count, …) | **dict** | Two Sum (index), word counts (count) |

### Check before you store ⚠️
Look up **first**, then add the current element. Otherwise an element can
"match itself", e.g. `[3, 3]`, target 6, or a single `3` with target 6.

---

## 2. Two Sum (LeetCode #1): the complement idea

- For each number `x`, the partner I need is the **complement** `target - x`.
- Question at each step: *"Have I already seen the complement, and **where**?"*
  → I need the index, so I use a **dict** `{value: index}`.

| Approach | Time | Space | Why |
|---|---|---|---|
| Brute force (all pairs) | O(n²) | O(1) | ~n²/2 pairs; no extra structure |
| Hashmap (one pass) | O(n) | O(n) | O(1) lookups; dict may hold n items |

**Gotchas:** inner loop starts at `i + 1` (never pair an element with itself);
check for the complement **before** storing the current number; test `[3, 3]`.

---

## 3. Contains Duplicate (LeetCode #217): the "seen" set

Question at each step: *"Have I seen **this value** before?"* → only yes/no → **set**.

| Approach | Time | Space | Notes |
|---|---|---|---|
| Brute force (all pairs) | O(n²) | O(1) | Time Limit Exceeded on big inputs |
| Sort, then compare neighbours | O(n log n) | O(1)–O(n)* | equal values end up next to each other |
| Loop + set, early exit ⭐ | O(n) | O(n) | stops at the **first** duplicate |
| `len(set(nums)) != len(nums)` | O(n) | O(n) | short, but always builds the **whole** set |

\* `nums.sort()` sorts in place; `sorted(nums)` makes a new list (O(n) space).

**Early exit matters:** with a million numbers and the duplicate at positions 0 and 1,
the loop version stops after 2 steps; the one-liner still processes all million.
Same Big-O, very different real speed.

**Gotcha:** sets are **unordered**. Never compare `list(set(nums)) == nums`; compare **sizes**.

---

## 3a. Valid Anagram (LeetCode #242): compare counts

- Anagram = **same letters, same number of times** → compare **counts** (dict), not just
  "seen or not" (a set would wrongly accept `"aacc"` vs `"ccac"`).
- Cheap early exit first: `len(s) != len(t)` → False in O(1).
- Two dicts compared with `==`: dict equality **ignores order** (unlike lists).
- Alternatives: `sorted(s) == sorted(t)` (O(n log n)); one dict counting **up** for `s`, **down** for `t`.
- Empty strings `""`, `""` **are** anagrams → True.
- Space follow-up: only lowercase letters → the dict has at most **26** keys → *(my answer: …)*

---

## 3b. Group Anagrams (LeetCode #49): "signature as key" ⭐

**Pattern:** to group things that are "equivalent", give each one a **signature**
that is identical for equivalent items, and use it as a **dict key**: `{signature: [items]}`.

```
signature("eat") == signature("tea") == signature("ate") == ('a','e','t')
```

- Signature options: the sorted letters (`tuple(sorted(w))` or `"".join(sorted(w))`), or a
  tuple of 26 letter counts.
- Keys must be **hashable**: a list can't be a key, a tuple or string can
  (see `notes/python_builtins.md`).
- "Create the list if missing, then append" → `setdefault` / `defaultdict(list)`.
- Answer = `list(d.values())`.
- Complexity (n words, max length k): *(my answer: …)*

---

## 3c. Top K Frequent Elements (LeetCode #347): hashing + bucket sort

**Two patterns combined:**

| Step | Pattern | What it does |
|---|---|---|
| 1. Count each number | **Hashing** (dict) | `{number: count}` |
| 2. Get the top k | **Bucket sort** (or a **heap**, see week 3) | rank by count without a full sort |

- "k most frequent" = rank by count, return **k numbers**. k is **not** a count threshold.
  (In an interview, confirm: *"k is the number of elements to return?"*)
- **Bucket sort trick:** a count can never exceed n, so use the count as an **index/key**:
  `buckets[count] = [numbers with that count]`.
- Walk counts **from n down to 1** (`range(n, 0, -1)`), collecting numbers until you have k.
- Ties: one bucket can hold **several** numbers, so check `len(result)`, not "how many buckets".
- Time **O(n)**: three linear passes, no sorting. Space **O(n)**.
- Alternatives: sort `count.items()` by value (O(n log n)); min-heap of size k (O(n log k), week 3).

**When to use bucket sort:** the values you'd sort by are **small whole numbers with a known
maximum** (like counts ≤ n). Use them as positions instead of sorting.

---

## 3d. Longest Consecutive Sequence (LeetCode #128): "only start at the beginning" ⭐

Unsorted numbers, longest run like 1,2,3,4. Must be **O(n)**, so sorting (O(n log n)) is out.

**Idea:**
1. Put every number in a **set** → "is x there?" is O(1).
2. For each `x`: if `x - 1` is in the set, **skip it**. x isn't the start of a run, and
   a smaller number will count it.
3. If `x - 1` is **not** in the set, x **starts** a run → count up: `x+1`, `x+2`, … until one is missing.
4. Keep the best length.

```
set = {100, 4, 200, 1, 3, 2}
100 → 99? no  → start → 101? no              → 1
4   → 3? yes  → skip
1   → 0? no   → start → 2 ✓ 3 ✓ 4 ✓ 5 ✗     → 4 ✅
2, 3 → skip (1 and 2 exist below them)
```

**In plain words: pick a number, then keep asking the set questions.**
1. "Is `x-1` in the set?" (one question) → yes: skip, x is in the middle of a run · no: x is a **start**
2. "Is `x+1` in the set? `x+2`? `x+3`?" (keep asking) → count while yes, stop at the first no
The set never changes; you only **ask** it things, and each question is O(1).

**Tip:** loop over the **set**, not the original list. With duplicates (`[1,1,1,2,3]`), looping
over the list would count the run from `1` three times.

**Why O(n) with a loop inside a loop:** each number is counted **once**, inside the run that
starts below it. Total inner steps across all starts ≤ n (amortised, like 3Sum's skip loop).
Without the start check it becomes O(n²): from 1 you count 1-4, from 2 you count 2-4 again…

**My first idea:** map each number to its neighbours (99 → 100, 101 → 100) and build runs as
numbers arrive. It works in principle, but when a number **bridges two runs** (`[1, 3, 2]`: 2 joins
[1] and [3]) you must merge them, which gets messy and slow. Fill the set **first**, then ask questions.

**Reusable idea:** "**Only start work at the beginning of something.**" If starting from every
element repeats work, find a cheap check that says where a group begins.

> I couldn't think of this one myself. That's normal: it's a learned trick. 🔁 Redo in 3 days.

**Code:** [`dsa/hashing/longest_consecutive.py`](../hashing/longest_consecutive.py) ✅ Dec 15

**My bugs:**
1. No `break` at the first missing number → counted every `n+i` in the set, even after a gap
   (`[1,3,5]` gave 2). The given examples had no gaps, so they passed anyway. **Test with gaps.**
2. No start check → O(n²) → TLE. Timing proved it: 2000 → 0.48 s, 4000 → 1.87 s, 8000 → 7.48 s
   (2× the input = 4× the time). After adding `if n - 1 in set_nums: continue`, 100,000 numbers took 0.047 s.

**Habit:** suspect O(n²)? **Double the input and time it.** If the time doubles it's O(n); if it quadruples, O(n²).

---

## Hashing family: summary

**The common thread:** a dict/set turns a slow search (loop inside a loop) into an **O(1) lookup**.

| Problem | Dict/set stores | Question it answers |
|---|---|---|
| Two Sum | `{value: index}` | "Have I seen the complement, and where?" |
| Contains Duplicate | `{value}` (set) | "Have I seen this before?" |
| Valid Anagram | `{letter: count}` | "Same counts?" |
| Group Anagrams | `{signature: [words]}` | "Which ones are equivalent?" |
| Top K Frequent | `{number: count}` → top k | "Which counts are highest?" |

**Clues:** count, frequency, seen before, duplicate, pair that adds up, group, anagram.

**"Top k" clues:** k most / k largest / k smallest / kth largest → **heap** in general,
**bucket sort** when the values are small whole numbers.

Interview phrasing: *"I'll count frequencies with a hashmap, then bucket sort to get the top k in O(n)."*

---

## 4. Time–space trade-off

The hashing pattern **spends memory to save time**: O(n) extra space turns
O(n²) time into O(n). Say this out loud in interviews:
> "I'm using a hash set to trade O(n) extra space for O(n) time instead of O(n²)."
