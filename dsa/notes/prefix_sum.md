# Pattern: Prefix sum (and prefix product)

> Precompute running totals once, so that any "everything before / after / between"
> question becomes a quick lookup instead of a fresh loop.

---

## 1. The idea

A **prefix** at position `i` is the total of everything **before** `i`.

```
nums:    3   1   4   2
prefix:  0   3   4   8   10
         ↑   ↑           ↑
     nothing 3      3+1+4+2
```

- `prefix[0] = 0`: nothing is before the first element.
- Each step: `prefix[i+1] = prefix[i] + nums[i]`, i.e. the previous total plus one more number.
- `prefix` has **n + 1** entries. The extra slot at the front avoids special cases.

**Starting value (the "identity"):**
| Operation | Start with | Why |
|---|---|---|
| sum | `0` | adding 0 changes nothing |
| product | `1` | multiplying by 1 changes nothing (0 would wipe everything out) |

---

## 2. Why it's useful: range sum in O(1)

"Sum of `nums[i..j]`" (both ends included):

```
sum(i..j) = prefix[j+1] - prefix[i]
```

Example: `nums = [3,1,4,2]`, sum of indexes 1..2 = 1 + 4 = 5
→ `prefix[3] - prefix[1] = 8 - 3 = 5` ✓

**Why:** `prefix[j+1]` is everything up to `j`. Subtract everything before `i`, and what's left is `i..j`.

| Approach | One query | q queries |
|---|---|---|
| Loop each time | O(n) | O(q · n) |
| Prefix sum | O(1) after O(n) build | O(n + q) |

You pay O(n) **once** and every query after that is free. That's the whole point.

---

## 3. Template

```python
# build: one pass, left → right
prefix = [0] * (len(nums) + 1)
for i in range(len(nums)):
    prefix[i + 1] = prefix[i] + nums[i]

# query: sum of nums[i..j]
total = prefix[j + 1] - prefix[i]
```

### Suffix = the same idea from the right
A **suffix** at `i` is the total of everything **after** `i`. Build it with a loop going
**right → left** (`range(n - 1, -1, -1)`).

**Prefix + suffix together** answers "everything except position i":
```
everything except i = (left of i) combined with (right of i)
                    = prefix[i]   combined with  suffix[i]
```
That's the key to **#238 Product of Array Except Self**. Working out the exact
indexes is your job. 🙂

### ⚠️ Two versions: length `n + 1` or `n`?

| | Range sum (template above) | Except-self (#238) |
|---|---|---|
| Length | `n + 1` | `n` |
| `prefix[i]` means | total of `nums[0..i-1]` | total of everything **left of i** |
| Edge value | `prefix[0] = 0` (extra "nothing yet" slot) | `prefix[0] = 1` (nothing on the left) |
| `suffix` | not needed | `suffix[n-1] = 1` (nothing on the right) |
| Why this length | `prefix[j+1] - prefix[i]` works for any range | one value **per index**, to match `answer[i]` |

In #238, **both** `prefix[i]` and `suffix[i]` leave out `nums[i]`:
```
i:        0    1    2    3
nums:     1    2    3    4
prefix:   1    1    2    6     ← product of everything LEFT of i
suffix:  24   12    4    1     ← product of everything RIGHT of i
answer:  24   12    8    6     ← prefix × suffix
```

---

## 4. Clues that point to prefix sum

| Problem says… | Think |
|---|---|
| "sum of subarray i..j", asked many times | prefix sum |
| "everything except index i" | prefix + suffix |
| "subarray with sum equal to k", "count subarrays with sum k" | prefix sum + **hashmap** (#560) |
| "left side equals right side", "pivot / balance index" | prefix sum vs total (#724) |
| no division allowed, product of the others | prefix + suffix product |

---

## 5. Prefix sum vs sliding window

Both work on **contiguous** subarrays. Pick like this:

| | Sliding window | Prefix sum |
|---|---|---|
| Shape | one window that moves | precompute once, query any range |
| Best for | longest / shortest with a condition | sums of ranges, "exactly k" counts |
| Negative numbers | often **breaks** (growing the window may lower the sum) | works fine |
| Extra space | O(1) or O(k) | O(n) for the prefix list |

**Rule of thumb:** if the numbers can be **negative** and the problem asks about an **exact sum**,
sliding window usually fails, so go for prefix sum + hashmap.

---

## 6. Common bugs

- **Off-by-one:** mixing up `prefix[j]` and `prefix[j+1]`. Always check with a tiny example on paper.
- **Wrong starting value:** starting a product at `0` makes everything 0.
- **Wrong loop direction for the suffix:** the suffix must be built right → left.
- **Zeros in product problems:** one zero → most answers are 0; two zeros → **all** are 0.
  That's why #238 bans division: you can't divide by 0.
- **Using O(n) space when O(1) is asked:** you can often reuse the output list and keep
  the suffix as a single running variable (#238 follow-up).

---

## 7. Problems

### Product of Array Except Self (LeetCode #238) ✅ Dec 13
**Code:** [`dsa/prefix_sum/product_except_self.py`](../prefix_sum/product_except_self.py)

**Approach:** two lists of length `n`.
- `prefix[i]`: product of everything left of i. Edge: `prefix[0] = 1`.
- `suffix[i]`: product of everything right of i. Edge: `suffix[n-1] = 1`.
- `answer[i] = prefix[i] * suffix[i]`.

**Time** O(n) (3 passes) · **Space** O(n) extra.

**What confused me (and the answers):**
1. *Why start with 1?* It's "empty" for multiplication (`1 × x = x`). Only the **edges** start at 1; the loops fill the rest.
2. *Does `suffix[i]` include `nums[i]`?* No. **Both** prefix and suffix exclude i, so left × right = everything except i.
3. *Length `n + 1` or `n`?* `n` here: one value per index, to match `answer[i]`. The `n + 1` version is for range sums.
4. *Doesn't the loop write `prefix[4]` when n = 4?* Only with the forward template (`prefix[i+1] = …`).
   The fix is to **look back**: start at 1, read `i-1`, write `i`.
   The suffix mirrors it: start at `n-2`, go backwards, read `i+1`, write `i`.

**Lesson:** I had the idea right away; the **indexes** were the hard part.
Fix: draw the table on paper (`i / nums / prefix / suffix / answer`) and fill it by hand before coding.

**Follow-up (☆, TODO):** O(1) extra space. Build the prefix directly in `answer`, then go
right → left with **one variable** for the running suffix.

### Later in the month
- ☆ #303 Range Sum Query – Immutable (the pure template)
- ☆ #724 Find Pivot Index
- ☆ #560 Subarray Sum Equals K (prefix sum + hashmap, a classic medium)
- ☆ #42 Trapping Rain Water (Hard): prefix **max** + suffix **max**, the same idea as #238 with `max` instead of `×`.
  `water[i] = min(maxLeft[i], maxRight[i]) - height[i]`, summed over all i.

### Don't confuse: #11 Container With Most Water vs #42 Trapping Rain Water
| | #11 Container | #42 Rain Water |
|---|---|---|
| Bars between | ignored (pick only 2 lines) | solid walls; water sits on them |
| Answer | area of the 1 best pair | **sum** of water at every position |
| Formula | `(r - l) × min(h[l], h[r])` | Σ `min(maxLeft[i], maxRight[i]) - h[i]` |
| Pattern | two pointers | prefix/suffix max (or two pointers) |
