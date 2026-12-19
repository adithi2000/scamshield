# Pattern: Binary search

> Halve the search space every step: 1,000,000 items → about 20 steps. **O(log n)**.

---

## 1. The idea

Guessing a number between 1 and 100 ("higher / lower"): you don't try 1, 2, 3…
You guess **50**. "Higher" → the answer is in 51..100, so half is gone. Guess **75**…

It works whenever one check tells you **which half to throw away**.
That needs the data to be **sorted**, or (more generally) a **yes/no question whose answers
flip only once**: `no no no no YES YES YES`.

---

## 2. Template 1: find a target in a sorted array

```python
lo, hi = 0, len(nums) - 1
while lo <= hi:                 # <= : a window of 1 element is still checked
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:    # target is to the right
        lo = mid + 1            # +1: mid is already ruled out
    else:                       # target is to the left
        hi = mid - 1
return -1                       # lo > hi: the window is empty, not found
```

**After the loop ends without finding it, `lo` is where the target WOULD be inserted**
(#35 Search Insert Position is exactly this: return `lo` instead of -1).

---

## 3. Template 2: binary search on the ANSWER ⭐ (very common in OAs)

The array isn't what you search. You search the **range of possible answers**.

Clue words: "find the **minimum** speed / capacity / days / time **such that** …",
"the **smallest** X that works", "the **largest** X that still works".

Steps:
1. What's the **smallest** possible answer, and the **largest**? → `lo`, `hi`
2. Write `works(x)`: "if the answer were x, would it be possible?" (usually a simple loop, O(n))
3. Check the flip: if x works, does every bigger x also work? (`no no no YES YES YES`)
4. Binary search for the **first YES**:

```python
lo, hi = smallest_possible, largest_possible
while lo < hi:                  # < : stop when lo == hi (that's the answer)
    mid = (lo + hi) // 2
    if works(mid):
        hi = mid                # mid might BE the answer, keep it
    else:
        lo = mid + 1            # mid fails → the answer is bigger
return lo
```

Time: **O(n · log(range))**: log(range) guesses, each `works()` costs O(n).

---

## 4. Clues that point to binary search

| Problem / story says… | Think |
|---|---|
| sorted array, find a value / position | Template 1 |
| "O(log n)" required | binary search |
| "minimum X such that…", "smallest capacity / speed / days" | Template 2 (on the answer) |
| "maximum X that still…" | Template 2, searching for the **last** YES |
| rotated sorted array | binary search, with one extra check for which half is sorted (#153) |

---

## 5. Common bugs

- **Infinite loop:** `lo = mid` (without +1) together with `while lo < hi`. With 2 elements left,
  `mid == lo` forever. Use `lo = mid + 1` when mid is ruled out.
- **`<=` vs `<`:** Template 1 uses `<=` (check every element); Template 2 uses `<` (stop when lo == hi).
  Don't mix them.
- **Wrong `hi`:** `len(nums)` vs `len(nums) - 1`; for "on the answer", is the max answer included?
- **`works()` returns the wrong direction:** check it by hand for one small and one big x.
- Forgetting that the input must be **sorted** (or the yes/no must flip only once).

---

## 6. Problems

### Impact Score (OA story) = H-Index II (LeetCode #275) 🔁 Dec 19
🔗 https://leetcode.com/problems/h-index-ii/

**Task:** citations `C` in **non-decreasing** order. Find the **largest h** such that there are
**at least h papers** with **at least h citations each**.

**Why it's confusing:** the same number h plays **two roles**:
- "at least **h** papers" → **how many** (a count)
- "with at least **h** citations each" → **how big** (a minimum value)

**Check one guess h in two steps:** (1) which papers have ≥ h citations? (2) is their count ≥ h?
`[0, 1, 3, 5, 6]`: h = 3 → papers 3, 5, 6 → 3 papers → 3 ≥ 3 ✅ · h = 4 → 5, 6 → 2 ≥ 4? ❌
The answers flip only once: ✅ ✅ ✅ ❌ ❌ → the answer is the **last ✅** (binary search signal).

**Brute force, O(n²):**
```python
best = 0
for h in range(len(C) + 1):                  # + 1: h = n must be tried ([10,10,10,10] → 4)
    count = len([c for c in C if c >= h])    # compare with the GUESS h, not with C[j]
    if count >= h:                           # "at least h papers"
        best = h                             # store h, not the count
return best
```

**Optimised, O(n) (or O(log n) with binary search): use the sorting**
- In a sorted list, the number of items at or to the right of index `i` is **`n - i`**.
  Those are the biggest items, and they're all ≥ `C[i]`. → **Counting becomes one subtraction.**
- `C[i]` is the **weakest** paper in that group. If the weakest reaches h, all of them do
  (ride rule: if the shortest person in a sorted line is tall enough, everyone is).

| | Brute force | Optimised |
|---|---|---|
| loop over | guesses **h** = 0 … n | indexes **i** = 0 … n-1 |
| the guess h is | the loop value | **`n - i`** (group size = the last n-i papers) |
| "how many have ≥ h" | counted with a loop | **`n - i`**, free |
| "each has ≥ h" | filter `c >= h` | the weakest one: **`C[i] >= n - i`** |

```
C:      0   1   3   5   6        n = 5
i=0: last 5 papers, weakest 0 → 0 ≥ 5? ❌
i=1: last 4 papers, weakest 1 → 1 ≥ 4? ❌
i=2: last 3 papers, weakest 3 → 3 ≥ 3? ✅ → h = n - i = 3   (first ✅ = biggest h → stop)
```
- **No ✅ at all** (e.g. `[0, 0, 0]`) → answer 0.

**Binary search version, O(log n):** find the **first i** with `C[i] >= n - i` (Template 2).
Why it flips only once: as i moves right, `C[i]` grows (sorted) and `n - i` shrinks → once ✅, always ✅.
`mid` is **the index being tested**, not the answer.
```python
lo, hi = 0, n            # hi = n, not n-1: lo ends at n when there's no ✅ → n - n = 0, no special if
while lo < hi:
    mid = (lo + hi) // 2
    if C[mid] >= n - mid:
        hi = mid         # mid might be the first ✅, keep it
    else:
        lo = mid + 1     # mid fails → the first ✅ is to the right
return n - lo            # lo = the first ✅ index → h = n - lo
```
Trace `[0,1,3,5,6]`: lo=0,hi=5 → mid=2 ✅ hi=2 → mid=1 ❌ lo=2 → stop → 5 − 2 = **3**.

**3 versions:** brute force O(n²) → walk O(n) → binary search O(log n).

**In my own words (how it finally clicked):**
1. If my **least** is `C[i]` (the weakest paper in the group from i to the end),
2. how many papers do I have with **at least** `C[i]` citations? → **`n - i`** (everything from i to the end).
3. The "at least" check: is my least (`C[i]`) **at least** how many papers I have (`n - i`)? → **`C[i] >= n - i`**
4. If yes → I have `n - i` papers, each with at least `n - i` citations → **h = `n - i` works** ✅

```
[0, 1, 3, 5, 6], i = 2:  least = C[2] = 3 · how many from here = n - i = 3 · 3 >= 3 ✅ → h = 3
```

**Memory line:** **`n - i` = the h being tested; `C[i]` = the weakest paper, which must reach h.**
**General trick:** in a **sorted** list, "how many are ≥ the item at i?" = **`n - i`**.
