# Pattern: Sliding window

> General Big-O, testing habits and the problem log are in `dsa_patterns.md`.

---

## 1. The idea

Many problems ask about a **contiguous** piece of an array or string (a subarray or substring):
*"longest substring with…", "max sum of k consecutive…", "smallest window containing…"*.

- **Brute force:** try every start and every end → O(n²) windows (often O(n³) with the check).
- **Sliding window:** keep **one** window `[left, right]` and **slide** it along:
  - move `right` forward to **grow** the window (take in a new element)
  - move `left` forward to **shrink** it (drop the oldest element) when it breaks the rule
  - update the **best answer** as you go

It's **two pointers moving in the same direction**, plus some memory of what's inside the window.

```
s = "a b c a b c b b"
     L   R            window = "abc"  (valid)
       L   R          window = "bca"  (slid: one in on the right, one out on the left)
```

---

## 2. Why it's O(n) (amortised, like 3Sum's skip loop)

Each element **enters** the window once (when `right` passes it) and **leaves** at most once
(when `left` passes it). `left` and `right` only move forward → at most 2n moves in total,
even if there's an inner `while` loop for shrinking.

---

## 3. Two kinds of window

### Fixed size (window always has k elements)
"Max sum of any k consecutive numbers"
```
window_sum = sum of the first k
for right from k to n-1:
    window_sum += arr[right]        # new element comes in
    window_sum -= arr[right - k]    # oldest element leaves
    best = max(best, window_sum)
```
Each slide is O(1): don't re-add the whole window.

### Variable size (grows and shrinks) ⭐
"Longest substring without repeating characters"

**Order matters, and depends on the memory you use:**

**With a SET → check first, then add.** A set can't show a duplicate after you add it
(adding `a` to `{a, b}` leaves `{a, b}`), so shrink **before** adding:
```
left = 0
window = set()
for right in range(len(s)):
    while s[right] in window:              # new char would be a duplicate
        window.remove(s[left])             # drop the oldest char
        left += 1
    window.add(s[right])                   # now it's safe to add
    best = max(best, right - left + 1)     # window length
```

**With a DICT of counts → add first, then check.** The count shows the problem:
```
left = 0
counts = {}
for right in range(len(s)):
    counts[s[right]] = counts.get(s[right], 0) + 1       # add
    while counts[s[right]] > 1:                          # rule broken (a count of 2)
        counts[s[left]] -= 1                             # remove the oldest
        left += 1
    best = max(best, right - left + 1)
```

Trace `"abcab"` (set version):
```
'a' → {a}        "a"     best 1
'b' → {a,b}      "ab"    best 2
'c' → {a,b,c}    "abc"   best 3
'a' → 'a' in set → remove 'a', left=1 → add → "bca"   best 3
'b' → 'b' in set → remove 'b', left=2 → add → "cab"   best 3
```
The inner `while` can remove **several** characters at once (e.g. `"abcc"`: at the 2nd `c` it
removes `a`, `b`, `c`).
- `right` moves every step (the `for` loop).
- `left` only moves when it has to (the inner `while`).
- Window length = `right - left + 1`.

---

## 4. Clues that point to sliding window
- **Contiguous** subarray / substring (not "any subset", not "pairs")
- **Longest / shortest / maximum / minimum** window with a condition
- "**k consecutive**" elements
- "**at most k** distinct / replacements / …"

Not sliding window: the elements don't need to be next to each other (→ hashing,
two pointers on sorted data, DP).

### ⚠️ Scary word: "permutation" / "anagram" inside a string
"Does s2 contain a **permutation** of s1?" (#567), "find all **anagrams** of p in s" (#438)
- **Don't generate permutations** (n! of them). A permutation = **same character counts**.
  So "is it a permutation?" → "are the counts equal?" (#242 idea).
- "**substring**" → contiguous → window.
- A permutation has the **same length** as s1 → **fixed-size** window of `len(s1)`.
- → **Fixed-size sliding window + dict of counts**: each step adds 1 char on the right,
  removes 1 on the left, then compares counts.

Only "**return all** permutations" (#46) means generating them → **backtracking** (week 4).
"Does one exist / count them" → compare counts, never generate.

**Checklist for a new problem:**
1. Contiguous part? → window
2. Size fixed or changing? → fixed: slide by 1; changing: grow/shrink
3. What do I need to know about the window? → set / dict / running number
4. Does a scary word reduce to something simpler? (permutation → same counts)

---

## 5. What to keep in memory for the window
| Condition | Memory |
|---|---|
| sum / average | a running number |
| no repeats | a **set** of what's inside |
| counts of characters / at most k distinct | a **dict** of counts |
| the min / max so far | a variable (Best Time to Buy and Sell Stock) |

---

## 6. Common bugs
- Forgetting to **remove** `s[left]` from the memory before moving `left`.
- **Adding to a set before checking for duplicates:** the set silently ignores the duplicate,
  so the shrink loop never runs. With a set, **check first, then add** (see §3).
- Window length off by one: it's `right - left + 1`.
- Updating `best` **before** the window is valid again.
- Recomputing the whole window each step (turns O(n) back into O(n·k)).
- **Forgetting `left += 1` inside the shrink `while`:** the window length never changes, so the
  condition never becomes False → infinite loop (shows up as TLE). Habit: in every `while`,
  point to the line that makes the condition False (#424).

---

## 7. Problems

### Best Time to Buy and Sell Stock (LeetCode #121)
- Window: `left` = buy day, `right` = sell day; `right` walks every day.
- If today is **cheaper** than the buy day, no day in between can be cheaper (left would
  already be there), so **jump** `left` straight to today. No inner loop needed.
- Simplest form: keep the **lowest price so far**; each day, best = max(best, price - lowest).
- No profit possible → return **0** (not trading). `best` starts at 0, so no special cases
  are needed for length 1 or 2.
- Time **O(n)**, space **O(1)**.
- My first version walked `left` one step at a time (still O(n) amortised, but more work) and
  had dead code (`buy` never read) → after simplifying: 15% → 50% on LeetCode.
  (Runtime percentiles are noisy; Big-O is what matters.)

### Longest Substring Without Repeating Characters (LeetCode #3)
- Variable window + **set** of the characters inside it.
- For each `right`: **while** `s[right]` is already in the set → remove `s[left]`, `left += 1`;
  **then** add `s[right]`; best = max(best, `right - left + 1`).
- Check **before** adding (a set silently ignores duplicates).
- Time **O(n)**: each character enters and leaves the set at most once (amortised).
  Space: the set holds at most one of each distinct character → O(min(n, alphabet size)).
- Tricky tests: `"dvdf"` → 3, `"abba"` → 2, `" "` → 1 (a space is a character), `""` → 0.
- I had solved this before without understanding it; with the pattern it clicked.

### Permutation in String (LeetCode #567) ✅ Dec 15
**Code:** [`dsa/sliding_window/permutation_fsw.py`](../sliding_window/permutation_fsw.py)
- "Permutation of s1" = **same character counts** → never generate permutations.
- "Substring" + same length as s1 → **fixed-size window** of `len(s1)`.
- Same template as #3, but `if right - left + 1 == window` instead of `while`:
  check counts → remove `s2[left]` → `left += 1`.
- **Trap:** `{'a': 0, 'b': 1} != {'b': 1}`. **Delete** the key when its count hits 0
  (or use `Counter` for both sides, which ignores zero counts when compared, Python 3.10+).
- `len(s1) > len(s2)` needs no special case: the window never fills → `False`.
- Time **O(n)**, space **O(1)**: at most 26 keys (lowercase only), so each dict comparison is O(26).

### Longest Repeating Character Replacement (LeetCode #424) ✅ Dec 15
**Code:** [`dsa/sliding_window/char_replacement.py`](../sliding_window/char_replacement.py)
- `k` = **budget of changes**: how many "wrong" letters a window may contain.
- Changes needed = `window length - count of the most frequent letter`.
  Keep the most frequent letter, because that needs the fewest changes
  (`AABA`: keep A → 1 change; keep B → 3 changes).
- Valid ⇔ changes needed `<= k`. Same variable-size template as #3: grow right, `while` invalid → shrink.
- Time **O(26·n) = O(n)**, space **O(1)** (≤ 26 keys).
- **My bug:** forgot `left += 1` in the while → infinite loop → TLE.
- ☆ Later: the famous trick of keeping `max_freq` as a variable that never decreases
  (no `max()` each step). Look at it only once this version feels easy.
