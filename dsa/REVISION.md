# One-page logic revision (read in 15 min; phone-friendly)

For each problem: **pattern → key idea → trap**. Code is in the pattern folders; details in `notes/`.
**Before reading the idea, cover it and say it out loud yourself.**

---

## Hashing: "have I seen it? / counts / group by a key"
| # | Problem | Key idea | Trap |
|---|---|---|---|
| 1 | Two Sum | dict `value → index`; for each x: is `target - x` in the dict? Then add x | check **before** adding (don't use the same element twice) |
| 217 | Contains Duplicate | set; already in it → True | |
| 242 | Valid Anagram | same character **counts** (dict / Counter) | different lengths → False straight away |
| 49 | Group Anagrams | key = `"".join(sorted(word))` → dict of lists | lists can't be keys; use a string / tuple |
| 347 | Top K Frequent | count → **buckets** indexed by frequency → walk from high to low → `[:k]` | k = how many items, not a minimum count |
| 128 | Longest Consecutive | set; **start only if `x-1` not in set**; count up `x+1, x+2…` | `break` at the first gap; loop over the set (duplicates) |
| CO | OddOccurrences | "light switch" set: add / remove; `return seen.pop()` | pairs can be anywhere, don't use positions |

## Two pointers: "sorted, or compare from both ends"
| # | Problem | Key idea | Trap |
|---|---|---|---|
| 125 | Valid Palindrome | l, r from the ends; skip non-alphanumerics; compare lowercase | skipping loops need `l < r` too |
| 167 | Two Sum II (sorted) | sum too small → `l += 1`, too big → `r -= 1` | |
| 15 | 3Sum | sort; fix `i` (skip if same as `i-1`); two pointers on the rest; on a match: record, move **both**, skip duplicate lefts | `m > 0` before `nums[m-1]`; `not in result` → TLE |
| 11 | Container With Most Water | area = `(r - l) * min(h[l], h[r])`; **move the shorter line** | compare **heights**, not indexes; width = `r - l` |

## Sliding window: "contiguous substring / subarray"
| # | Problem | Key idea | Trap |
|---|---|---|---|
| 121 | Best Time to Buy/Sell | track the **lowest price so far**; profit = price − lowest | |
| 3 | Longest Substring no repeat | set; `while s[r] in set`: remove `s[l]`, `l += 1`; then add; best = `r - l + 1` | set: **check first, then add** |
| 567 | Permutation in String | **fixed** window of `len(s1)`; counts dict; add right → if full: compare → remove left | **delete** a key at count 0 |
| 424 | Char Replacement | valid ⇔ `length − max count ≤ k`; `while` invalid → shrink | **`left += 1`** inside the while! |

## Prefix sum: "everything before / after / between"
| # | Problem | Key idea | Trap |
|---|---|---|---|
| 238 | Product Except Self | `prefix[i]` (left of i) × `suffix[i]` (right of i); both **exclude** i; edges = 1 | look **back** (`i-1`), not forward → no out of range |

## Stack: "most recent unfinished thing"
| # | Problem | Key idea | Trap |
|---|---|---|---|
| 20 | Valid Parentheses | push openers; closer: **empty → False**, top doesn't match → False, else pop | at the **end**: valid only if the stack is empty |

| 739 | Daily Temperatures | **monotonic stack** of waiting **indexes**; new day beats the top → pop, `answer[j] = i - j`; then push i | `>` not `>=` (equal isn't warmer); leftovers stay 0 |
| CO | Fish | **collision**: stack of survivors; fight only when top is → (1) and new is ← (0); bigger wins | `break` not `continue`; reset `alive = True` per fish; `while stack and …` |

**Stack vs two pointers vs dict:** many items **waiting at once** → stack · 2 positions + a rule for which end to drop → two pointers · "seen it? / counts", order doesn't matter → dict.

## Sorting
| # | Problem | Key idea | Trap |
|---|---|---|---|
| CO | MaxProductOfThree | sort once; max(last 3, first 2 × last 1) | two negatives make a positive; first 3 never helps |

## Maths / modulo
| # | Problem | Key idea | Trap |
|---|---|---|---|
| CO | BinaryGap | bits right → left: `x % 2`, `x // 2`; count zeros **between** 1s | trailing zeros aren't a gap |
| CO | CyclicRotation | new index = `(i + K) % n` | brackets; empty list → `% 0` crashes |

## Binary search (templates)
- **Sorted array:** `while lo <= hi`, `mid = (lo + hi) // 2`, move `lo = mid + 1` / `hi = mid - 1`.
- **On the answer** ("minimum X such that…"): `lo, hi` = smallest / largest possible answer;
  `while lo < hi`: `works(mid)` → `hi = mid` else `lo = mid + 1`; return `lo`.
- Spot it: "sorted / non-decreasing" or "minimum/maximum X such that" + a huge value range.
- **Courier / #875 Koko (on the answer):** search **k** (not the list): `lo = 1`, `hi = max(piles)`;
  works(k) = `sum(ceil(p / k)) <= h` → `hi = mid`, else `lo = mid + 1`; return `lo`.
  Traps: **ceil, not round**; `while lo < hi` with `hi = mid` (`<=` → infinite loop); don't look for "== h".
- **TapeEquilibrium (prefix sum):** total once; running `left`; `right = total - left`; P from **1 to N-1**;
  min starts at `float('inf')` (never `int(inf)`).
- **Sorted trick:** "how many items are ≥ the item at i?" = **`n - i`** (no counting loop).
- **H-Index II / Impact Score (#275):** largest h with "at least h items, each ≥ h".
  Brute: for each h, count `c >= h`, keep h if `count >= h`. Fast: first i with **`C[i] >= n - i`** → h = `n - i`
  (`n - i` = the h tested, `C[i]` = the weakest item, which must reach h).

---

## Universal traps (check before every submit)
1. **Start:** empty, 1 element, minimum size.
2. **During:** `pop()` / `[-1]` on empty? index `i+1` / `i-1` out of range? `while` that never ends?
3. **End:** leftovers after the loop? a `return` after the loop (else `None`)?
4. Negatives and zeros (starting `best = 0` is wrong if every value is negative).
5. Codility: the code in **their editor** = your final version; run their sample once.
