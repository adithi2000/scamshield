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

## 3a. Stack vs dict vs two pointers (they look the same at first!) ⭐

Ask: **"At each step, what do I need to know?"**

| I need to know… | Tool | Remembers | I can ask |
|---|---|---|---|
| "Have I **seen** this value? How many times?" | **dict / set** | everything so far, **no order** | any value, O(1) |
| "What's at **these two positions**?" | **two pointers** | **nothing extra**, just 2 indexes | only the 2 current elements |
| "What's the **most recent unfinished** thing?" | **stack** | unfinished things **in order** | **only the top** |

**Why a dict fails for brackets:** `"([)]"` has matching counts (`(`:1 `)`:1 `[`:1 `]`:1),
but it's invalid. A dict forgets **order**: it knows *what* was opened, not *what was opened last*.

**Why two pointers fails for brackets:** `"()[]{}"` is valid, but its two ends are `(` and `}`.
Matching pairs aren't at mirrored positions.

**Same "pair" idea, three tools:**
| Problem | Tool | Why |
|---|---|---|
| #1 Two Sum (unsorted) | dict | "seen `target - x`?", order doesn't matter |
| #167 Two Sum II (sorted) | two pointers | sorted order says which end to move; no memory needed |
| #20 Valid Parentheses | stack | order matters, and only the **latest** open one can be closed |

**Quick rule:** order doesn't matter → **dict** · sorted / compare ends → **two pointers** ·
order matters **and** only the latest counts → **stack**.

---

## 4. Common bugs

- **Popping or peeking an empty stack** → `IndexError`.
- **Forgetting to check the stack at the END**: things can still be left inside when the input runs out.
- Using `pop(0)` (front of the list, O(n)) instead of `pop()` (top, O(1)).
- Pushing the wrong thing: decide clearly **what** the stack holds (characters? indexes? numbers?).

---

## 5. Problems

### The Warehouse Robot's Loading Plan (OA) = Valid Parentheses (LeetCode #20) ✅ Dec 15
**Code:** [`dsa/stack/valid_parentheses.py`](../stack/valid_parentheses.py)
- **Translation:** input = a string of brackets · output = True/False ·
  rules = close only the most recent open one, with the same kind; never close what isn't open; nothing left open at the end.
- Opener → push. Closer → **stack empty? False** · top matches? pop · else False. End → valid only if the stack is empty.
- Time **O(n)**, space **O(n)** (worst case `"(((("`).

**My bugs:**
1. `for parn in stack` instead of `for parn in s` → the loop never ran → returned `None` (LeetCode shows `null`).
   **`null` = the function ended without hitting a `return`.**
2. The final empty check was indented **inside** the loop → it returned after the first character.
3. A closer with an empty stack was **silently ignored** (`if stack:` with no else) → `")"` would be True.
   Always handle the "nothing to match" case.

**Cleaner versions (optional, for later):**
- A dict `{')': '(', ']': '[', '}': '{'}` maps each closer to its opener → one `if` replaces the three `elif`s.
- `return not stack` replaces the last 3 lines.

### Coming next
- ⭐ #155 Min Stack
- ⭐ #739 Daily Temperatures (monotonic stack)
- ☆ #150 Evaluate Reverse Polish Notation
