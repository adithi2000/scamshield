# Pattern: Stack

> A pile of plates: you only touch the **top**. Last in, first out (**LIFO**).

---

## 1. The data structure

In Python, a plain **list** is a stack. Use only its end:

| Operation | Python | Cost |
|---|---|---|
| push (put on top) | `stack.append(x)` | O(1) |
| pop (take from top) | `stack.pop()` | O(1) |
| peek (look at top) | `stack[-1]` | O(1) |
| is it empty? | `not stack` | O(1) |
| size | `len(stack)` | O(1) |

⚠️ **`stack.pop()` and `stack[-1]` on an EMPTY list raise an error.** Always ask: "can the
stack be empty here?" before popping or peeking.

Don't use `stack.pop(0)` or `stack.insert(0, x)`: those touch the **front** of the list and cost O(n).
(If you need both ends, that's a queue → `collections.deque`, later in the month.)

---

## 2. Why a stack? What it remembers

A stack remembers **things that are still "open" / unfinished**, with the **most recent on top**.
Whenever the **latest unfinished thing** is the one you have to deal with next, think stack.

Everyday examples:
- **Undo** in an editor: undo the most recent action first
- **Back button** in a browser: go back to the most recent page
- **Function calls**: the most recently called function finishes first (the "call stack";
  that's what a `RecursionError` overflows)

---

## 3. Clues that point to a stack

| Problem / story says… | Think |
|---|---|
| brackets, tags, "opened and closed", nested boxes / crates / folders | stack of what's still open |
| "undo", "go back", "cancel the last" | stack of actions |
| "the next day / element that is greater (or smaller)" | **monotonic stack** (later: #739) |
| evaluate an expression, "operators and numbers" | stack of numbers (#150) |
| "most recent unfinished …" | stack |

---

## 4. Common bugs

- **Popping or peeking an empty stack** → `IndexError`.
- **Forgetting to check the stack at the END**: things can still be left inside when the input runs out.
- Using `pop(0)` (front of the list, O(n)) instead of `pop()` (top, O(1)).
- Pushing the wrong thing: decide clearly **what** the stack holds (characters? indexes? numbers?).

---

## 5. Problems

### The Warehouse Robot's Loading Plan (OA-style) / LeetCode link revealed after solving
- (fill in after solving: translation, approach, complexity, bugs)

### Coming next
- ⭐ #155 Min Stack
- ⭐ #739 Daily Temperatures (monotonic stack)
- ☆ #150 Evaluate Reverse Polish Notation
