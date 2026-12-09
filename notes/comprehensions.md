# Comprehensions (Python)

A **comprehension** builds a list, dict or set from a loop, in one expression.

---

## 1. List comprehension

```python
# normal loop
lengths = []
for msg in messages:
    lengths.append(len(msg))

# comprehension — same result
lengths = [len(msg) for msg in messages]
```

**Shape:** `[ WHAT_TO_KEEP  for ITEM in COLLECTION ]`
Read it out loud: *"`len(msg)`, for each `msg` in `messages`."*

## 2. With a filter (`if` at the end)

```python
long_msgs = [msg for msg in messages if len(msg) > 50]
```
*"Keep `msg`, for each `msg` in `messages`, only if it's longer than 50."*

## 3. if / else (goes at the FRONT)

```python
labels = ["long" if len(m) > 50 else "short" for m in messages]
```
- `if` **at the end** = filter (fewer items come out)
- `if … else` **at the front** = choose a value (same number of items)

## 4. Dict comprehension

**Shape:** `{ KEY: VALUE  for ITEM in COLLECTION }`

```python
lengths_by_msg = {msg: len(msg) for msg in messages}

prices = {"apple": 50, "mango": 80}
doubled = {name: price * 2 for name, price in prices.items()}   # loop over pairs
# {'apple': 100, 'mango': 160}
```

## 5. Set comprehension (unique values)

```python
first_words = {msg.split()[0] for msg in messages if msg}
```
Curly braces **without** a colon → set. With a colon → dict.

## 6. Looping over two lists together: `zip`

```python
names  = ["a", "b", "c"]
scores = [1, 2, 3]
paired = {n: s for n, s in zip(names, scores)}   # {'a': 1, 'b': 2, 'c': 3}
```
Cleaner and safer than looping over `range(len(names))` and indexing both lists.

## 7. Generator expression (round brackets)

```python
total_chars = sum(len(m) for m in messages)
```
Like a list comprehension, but it doesn't build the whole list in memory. It
produces one value at a time. More on this in A6 (generators).

---

## When NOT to use a comprehension
- The loop body does several steps or has side effects (`print`, saving a file).
- It no longer reads as one sentence, e.g. two `for`s plus an `if`.
- **Rule:** if I can't read it out loud as one sentence, I write a normal loop.

## Small cleanups I learned
| Instead of | Write |
|---|---|
| `True if x else False` | `bool(x)` |
| `True if x is not None else False` | `x is not None` |
| `for i in range(len(a)): … a[i], b[i]` | `for x, y in zip(a, b):` |
| `d.get(k)` then crash on `None + 1` | `d.get(k, 0) + 1` (default value) |

## Where to read more
Python tutorial §5.1.3 "List Comprehensions" and the end of §5.5 "Dictionaries".
