# Useful Python built-ins (that I keep needing)

---

## 1. `sorted()` vs `.sort()`

| | `sorted(x)` | `x.sort()` |
|---|---|---|
| Works on | **any iterable**: list, string, tuple, set, dict keys | **lists only** |
| Returns | a **new list** | `None` (sorts the list **in place**) |
| Original | unchanged | changed |
| Extra space | O(n) (new list) | no new list |
| Time | O(n log n) | O(n log n) |

```python
sorted("eat")            # ['a', 'e', 't']   ← a string gives a list of characters
sorted([3, 1, 2])        # [1, 2, 3]
sorted({"b": 1, "a": 2}) # ['a', 'b']        ← a dict gives its sorted keys

nums = [3, 1, 2]
nums.sort()              # nums is now [1, 2, 3]
x = nums.sort()          # ❌ x is None. Classic bug!
```

No need for `sorted(list(s))`: `sorted(s)` already accepts the string.

### Options
```python
sorted(nums, reverse=True)                   # descending
sorted(words, key=len)                       # by length
sorted(counts.items(), key=lambda kv: kv[1]) # dict pairs by value
```
`key=` takes a function that returns **what to sort by** for each item.

### Turning a sorted string back into a string
```python
"".join(sorted("eat"))   # 'aet'   ← join the characters with nothing in between
```

---

## 2. Dict views: `.keys()`, `.values()`, `.items()`

```python
d = {"aet": ["eat", "tea"], "abt": ["bat"]}
d.keys()     # dict_keys(['aet', 'abt'])
d.values()   # dict_values([['eat', 'tea'], ['bat']])
d.items()    # dict_items([('aet', ['eat', 'tea']), ('abt', ['bat'])])
```
- These are **views**, not lists. You can loop over them, use `in` and use `len()`, but not index them (`d.values()[0]` fails).
- They stay **live**: if the dict changes, the view shows the change.
- Need a real list (e.g. to return from a function, or to index)? Use `list(d.values())`.

```python
[v for v in d.values()]   # works, but it's just a slow way of writing…
list(d.values())          # ✅ the same thing, clearer
```
A comprehension that doesn't **transform** or **filter** anything is just a conversion; use `list()`.

---

## 3. Dict keys must be hashable (immutable)

| Can be a key ✅ | Can't be a key ❌ |
|---|---|
| `str`, `int`, `float`, `bool`, `None` | `list` |
| `tuple` (of hashable things) | `dict` |
| `frozenset` | `set` |

```python
d[[1, 2]] = 5            # TypeError: unhashable type: 'list'
d[(1, 2)] = 5            # ✅ tuple
d[tuple(sorted("eat"))]  # ✅ ('a', 'e', 't')
d["".join(sorted("eat"))]# ✅ 'aet'
```
**Why:** a dict finds keys by their hash. If a key could change after being stored,
its hash would change and the dict could never find it again.
The same rule applies to **set** items.

---

## 4. "Create the list if missing, then append": three ways

```python
# 1. what I wrote first: get + if/else
if d.get(key) is None:
    d[key] = [word]
else:
    d[key].append(word)

# 2. setdefault: returns the existing value, or inserts the default and returns it
d.setdefault(key, []).append(word)

# 3. defaultdict: missing keys are created automatically
from collections import defaultdict
d = defaultdict(list)    # pass the *function* list, not list()
d[key].append(word)
```
Same idea for counting: `defaultdict(int)` → `counts[word] += 1`
(equivalent to `counts[word] = counts.get(word, 0) + 1`).

⚠️ With `defaultdict`, even *reading* a missing key (`d["x"]`) creates it.
Use `"x" in d` to check without creating.
