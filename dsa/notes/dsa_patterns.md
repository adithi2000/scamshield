# DSA basics + problem log

Pattern notes:
- [Hashing](hashing.md)
- [Two pointers](two_pointers.md)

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

## 5. Testing habits

Always test beyond the given examples:
- **Empty** input `[]` and **one** element `[5]`
- **Duplicates** `[3, 3]`
- **Zeros and negatives** `[0, 4, 3, 0]`, `[-1, -2, -3]`
- **Unsorted** input `[3, 1, 2]` (caught my `list(set())` bug)
- The answer at the **start** and at the **end** of the list

---

## Problem log

| # | Problem | Pattern | Best Time / Space | Key insight |
|---|---|---|---|---|
| 1 | Two Sum | Hashing (dict) | O(n) / O(n) | look up the complement `target - x` |
| 217 | Contains Duplicate | Hashing (set) | O(n) / O(n) | "seen before?" + early exit |
| 242 | Valid Anagram | Hashing (counts) | O(n) / *?* | same letters **and** same counts; length check first |
| 49 | Group Anagrams | Hashing (signature key) | *?* | sorted letters as a tuple/string key |
| 347 | Top K Frequent Elements | Hashing + bucket sort | O(n) / O(n) | count → buckets by count → walk from high to low 🔁 |
