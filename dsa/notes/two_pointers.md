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

---

## 7. Problems

### Valid Palindrome (LeetCode #125)
*(fill in after solving: approach, time / space, gotchas)*

### Two Sum II (LeetCode #167)
*(fill in after solving)*
