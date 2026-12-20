# DSA basics + problem log

Pattern notes:
- [Hashing](hashing.md)
- [Two pointers](two_pointers.md)
- [Sliding window](sliding_window.md)
- [Prefix sum](prefix_sum.md)
- [Stack](stack.md)
- [Binary search](binary_search.md)

Solutions grouped by pattern: [../README.md](../README.md)

---

## 0. Big-O basics

Big-O = **how the work grows as the input grows** (not seconds).

| Big-O | Name | Typical code | 1,000 items → ~steps |
|---|---|---|---|
| O(1) | constant | dict/set lookup, `len()`, list index `a[i]` | 1 |
| O(log n) | logarithmic | binary search | 10 |
| O(n) | linear | one loop; `x in list`; building `set(list)` | 1,000 |
| O(n log n) | — | sorting (`sorted`, `.sort()`) | ~10,000 |
| O(n²) | quadratic | loop inside a loop over the same data | 1,000,000 |

Always state **both**:
- **Time:** how many steps in terms of n
- **Space:** how much **extra** memory (a dict/set/list that can grow to n items is O(n))

…and **why** (e.g. "one pass, O(1) lookups").

### Simplifying: drop constants, keep the biggest term
Big-O is about **growth**, so constant multipliers don't matter: if n doubles, 3n doubles too.

| Exact steps | Big-O |
|---|---|
| 3n (three passes) | O(n) |
| 2n + 100 | O(n) |
| n² + 5n | O(n²) (n² dominates) |
| n log n + n | O(n log n) |
| 500 | O(1) |

Say: *"Three passes, each O(n), so O(n) overall."* Not "O(3n)".
Constants still matter for real speed (1 pass beats 3), which is why early exits are worth it.

### Two sizes → two variables
If the input has two different sizes (n words, each up to k letters), use **both** in the answer,
e.g. O(n · k log k), not just O(n log n).

### Costs worth memorizing
| Operation | list | dict / set |
|---|---|---|
| `x in …` | **O(n)** (checks one by one) | **O(1)** average (hash jump) |
| add item | `append` O(1) | `d[k] = v` / `s.add(x)` O(1) |
| `len()` | O(1) (size is stored) | O(1) |
| build from n items | — | `set(nums)` **O(n)** (visits every item) |

---

## 5. Edge cases: how to find them BEFORE they find me ⭐

Passing the given examples proves very little. The examples are usually the *easy* cases.
Before coding (and again before submitting), go through this checklist **out loud**:

### 1. Read the constraints
- Min / max **length** (can it be empty? exactly the minimum, like 3 in 3Sum?)
- Value **range** (negatives? zero? huge numbers?)
- **Max size** → which complexity is allowed (n = 3000 → O(n²) is fine, O(n³) isn't;
  n = 10⁵ → you need about O(n log n) or better)
- Is the input **sorted**? Are values **unique**? (If it doesn't say, assume **not**.)
- **Which characters?** "lowercase English letters" → only 26 kinds (a fixed-size count array works);
  no spaces, digits or uppercase to worry about.
- **Two inputs?** Can one be longer than the other (#567: `len(s1) > len(s2)` → `False`)?

**When the problem feels "too simple, I have to assume everything":** the answers are in the
**constraints box** + the **examples** (e.g. #567's `"eidboaoo"` → False shows the letters must be
contiguous). Order: **constraints → examples → code**.
In a live interview, **ask out loud** ("only lowercase? can it be empty? what if s1 is longer?").
Interviewers expect clarifying questions; it's part of the test.

### 1b. The "3 moments" check ⭐ (do it BEFORE coding; write 3 edge cases first)
Most edge cases come from 3 moments in the code:

**Start: tiny input?** empty · length 1 · the minimum the constraints allow.

**During: before every operation, "what does this need to be safe?"**
| Operation | Needs | Ask | Where it bit me |
|---|---|---|---|
| `stack.pop()` / `stack[-1]` | non-empty stack | "what if it's empty here?" | #20: `")"` |
| `nums[i+1]` / `nums[i-1]` | index exists | "what at the first / last index?" | #238 |
| `d[key]` | key exists | "what if it was never seen?" | |
| `while …:` | a line that makes it False | "which line ends this loop?" | #424: no `left += 1` |
| `if` inside a loop | the right thing compared | "can this ever be False?" | #11: compared indexes |

**End: anything left over after the loop?** items still in the stack (`"(("`), the last
window / group not counted yet, a `return` missing after the loop (→ `None` / `null`).

### 2. The usual suspects
| Edge case | Example | Bug it catches |
|---|---|---|
| Empty / minimum size | `[]`, `""`, `[5]`, exactly 3 items | wrong early returns, index errors |
| **Duplicates** | `[3, 3]`, `[0,0,0,0]`, `[-2,0,0,2,2]` | repeated answers, "using the same element twice" |
| All the same | `[0]*3000` | infinite loops, repeated work |
| Zeros and negatives | `[0,4,3,0]`, `[-1,-2,-3]` | sign mistakes, wrong comparisons |
| Unsorted | `[3, 1, 2]` | relying on order (`list(set())`) |
| Answer at the start / end | target pair at index 0 or the last index | off-by-one in loops |
| Ties | two numbers with the same count | counting buckets instead of items |
| Nothing found | no valid pair / triplet | returning garbage instead of `[]` |
| **Large input** | max size, random values | hidden O(n) checks → TLE |

### 3. Habits
- **Trace one tricky case by hand** on paper before running.
- **Predict the output** before running each test. A surprise means a bug, or a gap in understanding.
- Put the edge cases in `__main__` **and keep them**; they guard against old bugs coming back.
- If a big test is slow, look for **hidden loops**: `in list`, `list.index`, `.count`,
  slicing, `sorted()` inside a loop.
- If the problem statement is unclear, **ask** (in an interview) or check every example
  against your understanding (on LeetCode).

This applies at work too: before calling a task "done", ask
*"what input would break this?"*, and try it.

---

## 6. Online assessments (OA): the pattern is hidden in a story ⭐

LeetCode says "subarray", "anagram", "sorted". OA questions say "a delivery truck", "server logs",
"a shopkeeper's prices". **Same patterns, disguised.** Process for every OA question:

### Step 0: Long story? Don't read it first ⭐
Read in this order:
1. **Input format**: what do I get? (array? string? grid? n and k?)
2. **Output format**: what do I return? (one number / yes-no / list) → the "find ___" part
3. **Sample input → output: solve it BY HAND.** "How did they get 7 from this?" often reveals
   the rule faster than the story does.
4. **Now skim the story** for the **one rule sentence**: look for *must, at most, maximum, minimum,
   such that, consecutive, each*. Names, shops and trucks are decoration.

Example: *"Ravi runs a bakery… the longest stretch of days where total sales never exceeded his budget K"*
→ input: n, K, array · output: a length · rule: longest **consecutive** days with sum ≤ K
→ **longest contiguous subarray with sum ≤ K** → sliding window.

### Step 1: Translate the story into plain data (2–3 min, on paper)
Strip the story. Write one line: **"Given ___ (array / string / grid / pairs), find ___ (max / count / yes-no)."**
| Story says… | Usually means… |
|---|---|
| "consecutive days / minutes / houses", "a continuous period" | contiguous subarray → **sliding window / prefix sum** |
| "pairs of people / items that…" | **hashing** or **sort + two pointers** |
| "find the minimum capacity / speed / days so that…" | **binary search on the answer** |
| "the next day with a higher price", "undo", "nested", "brackets" | **stack** |
| "top k", "k cheapest", "process in order of priority" | **heap** |
| "network", "friends of friends", "grid of cells", "dependencies" | **graph BFS / DFS** |
| "number of ways", "minimum cost to reach" | **DP** |

### Step 2: Read the constraints → they tell you the complexity
| n up to… | Needed |
|---|---|
| ~20 | exponential is ok (try all subsets) |
| ~1,000–3,000 | O(n²) is ok, **brute force may pass** |
| ~10⁵–10⁶ | O(n) or O(n log n) → you need a pattern |

### Step 3: Write the brute force FIRST, and submit it
- OAs usually score **hidden test cases** separately. A correct brute force often passes the
  small tests = **partial marks**. A clever solution that doesn't work = **zero**.
- The brute force also tells you **what is repeated** (that's where the pattern hides).

### Step 4: Optimise only the repeated work
Ask: "what am I recomputing in the inner loop?"
- re-summing a range → prefix sum / sliding window
- re-searching a list → set / dict
- re-scanning for something bigger/smaller → stack / sort
- trying every answer value → binary search on the answer

### Step 5: Time management
- Read **all** questions first; start with the easiest.
- Stuck for 15 min → submit the brute force, move on, come back later.
- Before final submit: run the edge cases (§5).

> Brute force is not failure. It's step 3 of the process. The skill is going from
> brute force → "what's repeated?" → pattern.

---

## 7. Modulo `%`: the cyclic trick ⭐

`a % n` = the **remainder** after dividing a by n. Its results always **cycle** through `0 … n-1`:

```
a:      0 1 2 3 4 | 5 6 7 8 9 | 10 11 …
a % 5:  0 1 2 3 4 | 0 1 2 3 4 |  0  1 …
        1st lap     2nd lap     3rd lap
```
Every n steps you're back at the start, so only the **leftover steps after full laps** matter.
That's exactly what the remainder is. **Indices of a circle = remainders.**

**Clock example:** 10 o'clock + 5 hours = `(10 + 5) % 12 = 3`.

### Where it's used
| Need | Use | Example |
|---|---|---|
| wrap an index around a circular list | `(i + k) % n` | Codility CyclicRotation |
| k bigger than the length (k full laps are useless) | `k % n` | rotate by 1,000,000 → only `k % n` steps matter |
| even / odd | `x % 2 == 0` | |
| last digit / last bit | `x % 10`, `x % 2` (then `x // 10`, `x // 2` to drop it) | BinaryGap (bits right → left) |
| "every k-th item" | `i % k == 0` | |
| repeat a pattern | `pattern[i % len(pattern)]` | |

### ⚠️ Traps
- **Brackets:** `%` binds like `*` and `/`, tighter than `+`.
  `i + k % n` = `i + (k % n)` ❌ · `(i + k) % n` ✅ shift first, then wrap.
- **`% 0` crashes** (`ZeroDivisionError`): an empty list has `n = 0`. Check for it first.
- **Negative numbers:** in Python, `-1 % 5 = 4` (always in `0 … n-1`), which is handy for moving
  **left** around a circle: `(i - k) % n`. (Java/C++ give `-1` instead, so careful if you switch languages.)

---

## Problem log

| # | Problem | Pattern | Best Time / Space | Key insight |
|---|---|---|---|---|
| 1 | Two Sum | Hashing (dict) | O(n) / O(n) | look up the complement `target - x` |
| 217 | Contains Duplicate | Hashing (set) | O(n) / O(n) | "seen before?" + early exit |
| 242 | Valid Anagram | Hashing (counts) | O(n) / *?* | same letters **and** same counts; length check first |
| 49 | Group Anagrams | Hashing (signature key) | *?* | sorted letters as a tuple/string key |
| 347 | Top K Frequent Elements | Hashing + bucket sort | O(n) / O(n) | count → buckets by count → walk from high to low 🔁 |
| 125 | Valid Palindrome | Two pointers (opposite ends) | O(n) / O(1) | skip non-alphanumerics; compare lowercase |
| 167 | Two Sum II | Two pointers (sorted) | O(n) / O(1) | too small → left++, too big → right-- |
| 15 | 3Sum | Sort + fix one + two pointers | O(n²) / O(n) | record → move both → skip duplicates 🔁 |
| 121 | Best Time to Buy and Sell Stock | Sliding window / running min | O(n) / O(1) | track the lowest price so far; profit = price - lowest |
| 3 | Longest Substring Without Repeating Characters | Sliding window (variable) + set | O(n) / O(min(n, alphabet)) | check the set before adding; shrink from the left 🔁 |
| 238 | Product of Array Except Self | Prefix + suffix product | O(n) / O(n) | both exclude i; edges = 1; look back (i-1), not forward 🔁 |
| 11 | Container With Most Water | Two pointers (opposite ends, unsorted) | O(n) / O(1) | move the SHORTER line; compare heights, not indexes; width = right - left |
| 567 | Permutation in String | Sliding window (FIXED size) + dict of counts | O(n) / O(1) (≤26 keys) | permutation = same counts; del key at 0 before comparing; same template as #3 with if instead of while |
| 128 | Longest Consecutive Sequence | Hashing (set) + "only start at the beginning" | O(n) / O(n) | skip n if n-1 in set (continue); stop counting at the first gap (break); loop over the set 🔁 |
| 424 | Longest Repeating Character Replacement | Sliding window (variable) + dict of counts | O(n) / O(1) | valid ⇔ length - max count <= k; k = change budget; left += 1 in the while! |
| 20 | Valid Parentheses (OA: warehouse robot) | Stack of open brackets | O(n) / O(n) | closer on empty stack → False; check empty at the END (outside the loop); null = no return hit |
| 739 | Daily Temperatures (OA: weather station) | Monotonic stack of waiting indexes | O(n) / O(n) | new day answers the waiting days it beats (while); store indexes; > not >= |
| 875 | Koko Eating Bananas (OA: night-shift courier) | Binary search on the ANSWER | O(n log max) / O(1) | lo=1, hi=max(piles); works(k)= sum(ceil(p/k)) <= h; ceil not round; while lo < high with high = mid |
