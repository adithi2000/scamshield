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
- (fill in as you solve)
