# Python gotchas (traps I've learned about)

---

## 1. Mutable default arguments ⭐ (interview classic)

```python
def add_msg(msg, inbox=[]):
    inbox.append(msg)
    return inbox

add_msg("hi")      # ['hi']
add_msg("hello")   # ['hi', 'hello']   ← remembers the previous call!
```

**Why:** the default `[]` is created **once**, when Python reads the `def` line,
not on every call. Every call without `inbox` shares **that same list object**.

- **Mutable** (can change in place) → `list`, `dict`, `set` → ❌ dangerous as defaults
- **Immutable** → `None`, `int`, `float`, `str`, `tuple` → ✅ safe as defaults

**Fix:** default to `None`, create the new object inside:
```python
def add_msg(msg, inbox=None):
    if inbox is None:
        inbox = []          # fresh list every call
    inbox.append(msg)
    return inbox
```

**In dataclasses** the same problem is blocked for you:
```python
from dataclasses import dataclass, field

@dataclass
class Message:
    tags: list[str] = []                          # ❌ ValueError
    tags: list[str] = field(default_factory=list) # ✅ new list per object
```
`default_factory=list` = "call `list()` each time an object is created".

---

## 2. `==` vs `is`

| | Asks | Example |
|---|---|---|
| `==` | Do they have **equal values**? | `[1, 2] == [1, 2]` → True |
| `is` | Are they the **same object** in memory? | `[1, 2] is [1, 2]` → False |

- `id(x)` shows an object's identity. Same `id` means `is` is True.
- `b = a` does **not** copy; it's a second name for the same object.
- A plain class with no `__eq__` makes `==` behave like `is`, so two objects
  with identical data are **not equal**. `@dataclass` writes `__eq__` for you,
  which compares the fields.
- Use `is` only for `None` (and `True`/`False`): `if x is None:`

---

## 3. Referring to a method vs. calling it

```python
msg.word_count      # the method itself → <bound method ...>
msg.word_count()    # calls it → 12
```
Forgetting the `()` is a silent bug: no error, just the wrong output.

Dunder methods (`__repr__`, `__eq__`, `__len__`, …) are called **by Python** for you:
`print(msg)` calls `__repr__`, `msg1 == msg2` calls `__eq__`, `len(ds)` calls `__len__`.

---

## 4. Truthy and falsy values

Falsy: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`. **Everything else is truthy**, including `-1`.

Trap: `str.find()` returns `-1` when not found (truthy!) and `0` when found at the
start (falsy!). For "does it contain?" use `in`:
```python
"otp" in text        # ✅ True / False
```

`or` / `and` return **one of the values**, not necessarily `True`/`False`:
```python
-1 or "x"     # -1
0 or "x"      # 'x'
```

---

## 5. `dict[key]` vs `dict.get(key)` vs `dict.get(key, default)`

```python
counts = {}
counts["hi"]          # KeyError
counts.get("hi")      # None   → None + 1 crashes with TypeError
counts.get("hi", 0)   # 0      → safe for counting
```

---

## 6. Shadowing names

```python
def word_counts(messages):
    word_counts = {}      # same name as the function, which hides it inside
```
It works, but it's confusing, and it breaks if you ever need to call the
function from inside itself. The same thing happens with built-ins:
naming a variable `list`, `dict`, `str`, `id` or `type` hides the real one.

---

## 7. Sets are unordered

```python
nums = [3, 1, 2]
list(set(nums))              # might be [1, 2, 3], NOT guaranteed to keep the original order
list(set(nums)) == nums      # ❌ can be False even with no duplicates
len(set(nums)) == len(nums)  # ✅ compare sizes, not order
```
Never rely on the order of items that come out of a set (or of `list(set(x))`).

---

## 8. Negative indexes wrap around (silent bug)

```python
nums = [10, 20, 30]
nums[-1]    # 30  ← the LAST element, not an error
```
So "compare with the previous element" needs a guard:
```python
if m > 0 and nums[m] == nums[m - 1]:   # ✅ at m = 0 there is no previous element
    continue
```
Without `m > 0`, at `m = 0` Python compares `nums[0]` with `nums[-1]` (the last one).
In 3Sum on `[0, 0, 0]` that wrongly skips the first 0 → returns `[]` instead of `[[0, 0, 0]]`.
No error is raised, just a wrong answer.

---

## 9. Redundant booleans

| Instead of | Write |
|---|---|
| `True if x else False` | `bool(x)` |
| `True if a == b else False` | `a == b` |
| `True if m is not None else False` | `m is not None` |

---

## 10. Truthiness: empty things count as False

Empty containers and zero are "falsy"; anything with content is "truthy":
`[]`, `""`, `{}`, `set()`, `0`, `None` → False · `['(']`, `"a"`, `{1: 2}`, `5` → True

```python
stack = []
not stack     # True  → "the stack is EMPTY"
stack = ['(']
not stack     # False → "the stack has something"
```

| Code | Read as |
|---|---|
| `if not stack:` | "if the stack is **empty**" |
| `if stack:` | "if the stack **has something**" |

Pythonic: write `if not stack:` instead of `if len(stack) == 0:`.
⚠️ Careful with numbers: `if count:` is False when `count == 0`, which might be a valid value.
