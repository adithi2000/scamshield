# DSA roadmap — December 2026 (pattern first)

**Goal by 31 Dec:** recognize the common interview patterns and solve easy + standard
medium problems with them.

**Daily (~2 h):**
1. **Learn the pattern (20–30 min):** read its section below; Claude teaches it
   (signals, template, why it works). Add it to the pattern's note in `dsa/notes/` (e.g. `hashing.md`, `two_pointers.md`).
2. **Solve 2–3 problems with it (~1.5 h):** 25 min of trying before a hint;
   brute force first if stuck, then the optimal version; time + space with the *why*.
3. **Log it:** add a row to the problem log in `dsa/notes/dsa_patterns.md`.

⭐ = core (must do) · ☆ = stretch (if time allows) · 🔁 = redo from scratch on revision day

---

## How to recognize the pattern (the most important table)

| If the problem says / needs… | Think of… |
|---|---|
| "have I seen it?", counts, pairs that add up, grouping | **Hashing** (dict / set) |
| sorted array, pair/triplet with a target sum, palindrome, compare from both ends | **Two pointers** |
| longest / shortest **contiguous** substring or subarray with a condition | **Sliding window** |
| sum of a range i..j, "everything except i", subarray sum = k | **Prefix sum** (+ suffix, + hashmap) |
| matching brackets, "next greater/smaller", undo, nested structure | **Stack** |
| sorted input, "find the minimum X such that…", O(log n) required | **Binary search** |
| linked nodes, reverse, cycle, middle, merge | **Linked list** (fast/slow pointers) |
| hierarchy, recursion on left/right, depth, paths | **Trees** (DFS / BFS) |
| "k largest / smallest / most frequent", streaming top-k | **Heap** |
| grid of cells, connections, dependencies, shortest steps | **Graphs** (BFS / DFS) |
| "all combinations / subsets / permutations" | **Backtracking** |
| "number of ways", "min/max cost", choices that overlap | **Dynamic programming** |

---

## Week 1 (Dec 10–16): Arrays & Hashing, Two Pointers, Sliding Window

### Arrays & Hashing
- [x] ⭐ 1 Two Sum
- [x] ⭐ 217 Contains Duplicate
- [x] ⭐ 242 Valid Anagram
- [x] ⭐ 49 Group Anagrams
- [x] ⭐ 347 Top K Frequent Elements — 🔁 redo ✅ Dec 11 (solved alone) · redo again on revision day
- [x] ⭐ 238 Product of Array Except Self (prefix/suffix idea)
- [x] ☆ 128 Longest Consecutive Sequence

### Two Pointers
- [x] ⭐ 125 Valid Palindrome
- [x] ⭐ 167 Two Sum II (sorted input)
- [x] ⭐ 15 3Sum
- [x] ☆ 11 Container With Most Water

### Sliding Window
- [x] ⭐ 121 Best Time to Buy and Sell Stock
- [x] ⭐ 3 Longest Substring Without Repeating Characters
- [x] ☆ 424 Longest Repeating Character Replacement
- [x] ☆ 567 Permutation in String

**Revision day (Dec 16):** redo 🔁 1, 49, 15, 3 from scratch without notes.
**Dec 18–19:** redo 🔁 128 Longest Consecutive Sequence (learned trick, Dec 15).

---

## Week 2 (Dec 17–23): Stack, Binary Search, Linked List, Trees

### Stack
- [x] ⭐ 20 Valid Parentheses
- [ ] ⭐ 155 Min Stack
- [ ] ⭐ 739 Daily Temperatures (monotonic stack)
- [ ] ☆ 150 Evaluate Reverse Polish Notation

### Binary Search
- [ ] ⭐ 704 Binary Search
- [ ] ⭐ 35 Search Insert Position
- [ ] ⭐ 153 Find Minimum in Rotated Sorted Array
- [ ] ☆ 33 Search in Rotated Sorted Array
- [ ] ☆ 875 Koko Eating Bananas (binary search on the answer)

### Linked List
- [ ] ⭐ 206 Reverse Linked List
- [ ] ⭐ 21 Merge Two Sorted Lists
- [ ] ⭐ 141 Linked List Cycle (fast / slow pointers)
- [ ] ☆ 19 Remove Nth Node From End of List

### Trees
- [ ] ⭐ 104 Maximum Depth of Binary Tree
- [ ] ⭐ 226 Invert Binary Tree
- [ ] ⭐ 100 Same Tree
- [ ] ⭐ 102 Binary Tree Level Order Traversal (BFS)
- [ ] ☆ 98 Validate Binary Search Tree

**Revision day (Dec 23):** redo 🔁 20, 739, 153, 206, 102.

---

## Week 3 (Dec 24–31): Heap, Graphs, Backtracking, DP intro, LRU

### Heap / Priority Queue
- [ ] ⭐ 1046 Last Stone Weight
- [ ] ⭐ 215 Kth Largest Element in an Array
- [ ] ☆ 973 K Closest Points to Origin

### Graphs
- [ ] ⭐ 200 Number of Islands
- [ ] ⭐ 994 Rotting Oranges (multi-source BFS)
- [ ] ⭐ 207 Course Schedule (cycle detection)

### Backtracking
- [ ] ⭐ 78 Subsets
- [ ] ☆ 46 Permutations
- [ ] ☆ 39 Combination Sum

### Dynamic Programming (1-D intro)
- [ ] ⭐ 70 Climbing Stairs
- [ ] ⭐ 198 House Robber
- [ ] ☆ 322 Coin Change

### Design
- [ ] ⭐ 146 LRU Cache (hashmap + doubly linked list; reused in ScamShield F3)

**Final revision (Dec 30–31):** one 🔁 problem per pattern, timed (25 min each), out loud
as if in an interview: explain → brute force → optimize → code → test → complexity.

---

## Interview routine (practise it on every problem)
1. Repeat the problem in my own words; ask about edge cases (empty? duplicates? negatives?).
2. Say the brute force and its complexity.
3. Spot the pattern from the table above → describe the optimal idea.
4. Code it.
5. Walk through one example by hand; test the edge cases.
6. State time + space with the why.
