# Pattern: Two pointers

> General Big-O, testing habits and the problem log are in `dsa_patterns.md`.

---

## 1. The idea

Instead of a **loop inside a loop** (comparing every pair → O(n²)), use **two indices**
that move through the data in **one pass** (O(n)), and decide at each step **which one to move**.

---

## 2. Variation 1: opposite ends ⬅️ ➡️

Start one pointer at the **beginning**, one at the **end**, and move them **towards each other**.

```
[ 1, 3, 4, 6, 8, 11 ]
  L                R      → compare, then move L right, or R left, or both
```

### Template (pseudocode)
```
left = 0
right = len(arr) - 1
while left < right:
    look at arr[left] and arr[right]
    decide: move left forward, move right backward, or both
```
- `left < right` stops the loop when the pointers meet.
- Every step moves at least one pointer, so there are at most n steps → **O(n)** time.
- Only two index variables → **O(1)** extra space.

### Why it works on a sorted array ⭐ (the key insight)
Looking for two numbers that add up to `target` in a **sorted** array:
- sum **too small** → move **left** forward (the only way to get a bigger number)
- sum **too big** → move **right** backward (the only way to get a smaller number)
- sum **equal** → found it

Each move **rules out** a whole group of pairs that can never work, so one pass is enough.

### No sorted array? You still need a reason to move ⭐
Two pointers doesn't really need **sorted** input. It needs a **rule that says which pointer
is safe to move**: one that throws away only pairs that can't be the answer.
- Sorted pair-sum (#167): the sorted order gives the rule (too small → left, too big → right).
- Palindrome (#125): the rule is "both ends must match", so move both.
- **Container (#11):** the array is **not sorted**. The rule comes from the formula itself (see below).

### Container With Most Water (#11): why move the shorter line?
`area = (right - left) × min(height[left], height[right])`

**My idea:** if `height[left] < height[right]`, move left in the hope of finding a taller line;
otherwise move right. ✅ Correct, and here's **why it's safe**:

Say the left line is the shorter one. Pair it with **any** line inside (closer to it):
- the **width gets smaller** (always, moving inward)
- the **height can't go up**: it's still capped by `min(…)`, and the left line is already the cap

→ Every other pair using this short left line is **worse or equal** to the current one.
So the current area is the **best it can ever do**. Record it and throw that line away (`left += 1`).

Moving the **taller** line can never help: the width shrinks, and the height is still stuck at the short line.

**Equal heights:** move either one (or both). Neither line can do better with anything inside,
because the height is capped at that value and the width only shrinks.

### Used for
- Pair with a target sum in a **sorted** array (Two Sum II)
- **Palindrome** checks (compare from both ends)
- Triplets (3Sum: fix one number, two pointers on the rest)
- Container With Most Water (move the shorter side)

---

## 3. Variation 2: same direction 🐢🐇 (slow / fast)

Both pointers start at the **left**. The **fast** one explores; the **slow** one marks
where to **write** or **keep** the next good element.

```
[ 0, 1, 0, 3, 12 ]   move zeros to the end, in place
  S
  F                  F scans every element; when F finds a non-zero, write it at S and move S
```
Used for: remove duplicates in place, move zeros, and (in week 2) linked lists:
find the middle, detect a cycle.

---

## 4. Clues that point to two pointers
- The input is **sorted** (or sorting first is allowed)
- Find a **pair / triplet** with a target sum
- **Palindrome**, or compare **from both ends**
- Do it **in place** / with **O(1) extra space**
- "Remove / move elements" without making a new list

---

## 5. Hashing vs. two pointers for pair-sum

| | Hashing (Two Sum #1) | Two pointers (Two Sum II #167) |
|---|---|---|
| Needs sorted input? | No | **Yes** |
| Time | O(n) | O(n) |
| Extra space | O(n) | **O(1)** |

If the input is **sorted**, two pointers saves the memory. If it isn't, sorting first costs
O(n log n) **and** loses the original indices, so hashing is usually better there.

---

## 6. Common bugs
- **Skipping without a bounds check:** when skipping characters (e.g. non-letters in a
  palindrome), keep checking `left < right` inside the skip loop, or a pointer runs off the end.
- **`<` vs `<=`:** with `left <= right` the two pointers can land on the **same** element,
  which is wrong for "two different elements" problems.
- **Forgetting to move a pointer** in some branch → infinite loop.
- **1-indexed answers** (Two Sum II): add 1 to the indices.
- **A line at the wrong indentation:** a pointer move placed under the `while` instead of
  inside one branch runs on **every** step and skips pairs. In Python, indentation is logic.
- **Every branch must move a pointer**, including the "found it" branch, or the loop never ends.
- **Hidden slow checks:** `x not in some_list` inside a loop is O(len(list)) each time
  (3Sum: O(n² × k) → TLE). Avoid duplicates by **skipping with pointers**, or use a **set**.

---

## 7. Complexity: nested loops don't always multiply (amortised analysis)

```python
while left < right:
    ...
    while left < right and nums[left] == nums[left - 1]:   # inner skip loop
        left += 1
```
Looks like an extra loop, but for one outer iteration:
- `left` only moves **right**, `right` only moves **left**, and they stop when they meet,
- so **all** the moves together (main loop + skip loop) are at most **n**.

The skip loop doesn't add work. It takes steps the main loop would have taken anyway.
**Ask: "in total, how many times can the inner code run?"**, not "how many loops are there?"
If the inner loop moves a pointer that **never goes back**, its total is bounded by n.
(The same idea makes sliding window O(n).)

---

## 8. Problems

### Valid Palindrome (LeetCode #125)
- Pointers at both ends; **skip** non-alphanumeric characters; compare lowercase.
- Skipping with `continue` brings you back to the `while left < right` check, so a pointer
  can never run off the end.
- Space: building a cleaned copy (`s.lower()`, `casefold()`, `strip()`, `s[::-1]`) is **O(n)**.
  For **O(1)**, work on the original string and lowercase only the two characters compared.
- OA variant: "no `isalnum()` / `lower()`" → write helpers with character ranges
  (`"a" <= c <= "z"`, see `notes/python_builtins.md` §1b).
- Edge cases: `" "` and `".,"` → True (nothing left = palindrome); `"0P"` → False.

### Two Sum II (LeetCode #167)
- Sorted input → too small: `left += 1`; too big: `right -= 1`; equal: return `[left+1, right+1]`.
- Time O(n), space **O(1)** (the reason it exists: hashmap Two Sum is O(n) space).
- Use `if / elif / else`: the three cases are mutually exclusive.
- No special case needed for length 2; the loop already handles it.

### 3Sum (LeetCode #15) ⭐
**Reduce to a known problem:** sort → fix `nums[m]` → Two Sum II on the rest with
target `-nums[m]`.

On a match: **record → move both → skip equal `left` values.**
- **Move both:** any other pair with the same left value needs the same right value
  (that's the same triplet), so new pairs must be strictly inside.
- **Don't `break`:** one fixed number can have several pairs.
- **No duplicate triplets**, without searching the result list:
  1. skip a repeated fixed number: `if m > 0 and nums[m] == nums[m-1]: continue`
     (`m > 0` because `nums[-1]` is the **last** element, see gotchas §8)
  2. after a match: `while left < right and nums[left] == nums[left-1]: left += 1`
- Time **O(n²)**: sort O(n log n) + n outer iterations × O(n) pointer moves (amortised).
  Space: `sorted()` makes a copy → O(n) (`nums.sort()` in place avoids it); output not counted.

**My bug journey (worth remembering):** ignored the fixed number → `break` after the first
match → infinite loop (no move on match) → wrong direction (`sum_ > 0` instead of `> target`)
→ move lines at the wrong indentation → `not in result` was O(k) → TLE → removed it but
duplicates came back → added the `left` skip ✅. Test with **duplicates and big inputs**,
not just the examples.

### Container With Most Water (LeetCode #11) ✅ Dec 13
**Code:** [`dsa/two_pointers/container_water.py`](../two_pointers/container_water.py)
- Two pointers from both ends; the array is **not sorted**. The "move rule" comes from the formula (see §2).
- `area = (right - left) * min(height[left], height[right])`; keep the best.
- Move the **shorter** line. Equal heights → move either.
- Time **O(n)**, space **O(1)**.

**My bugs (worth remembering):**
1. `min(...)**2`: a square, but the container is a **rectangle** (width × height).
2. `left - right`: a negative width → negative area → silently returns 0. Width = `right - left`.
3. `if left < right`: compared **indexes**, which is always True inside the loop → only ever moved left.
   Compare the **values**: `height[left] < height[right]`.

**Lesson:** when a condition is always True inside the loop, it's comparing the wrong thing.
Trace a small example by hand (`[8,7,2,1]`) to catch it.
