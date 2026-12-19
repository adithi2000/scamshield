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

## 3b. Monotonic stack: "next greater / smaller element" ⭐ (common in OAs)

**Story clues:** "for each day, how many days until a **warmer** day / a **higher** price?",
"the **next** taller building to the right", "the nearest smaller value".

**Brute force:** for each i, scan right until you find something bigger → **O(n²)**.

**Idea:** keep a stack of items that are **still waiting** for their answer.
When a new item arrives, it **is** the answer for every waiting item that's smaller than it,
so pop those (and record their answer). Then the new item waits too.
The stack is always ordered (e.g. decreasing from bottom to top), hence "monotonic".

```python
answer = [0] * n                 # default when nothing greater ever comes
stack = []                       # holds INDEXES (so we can compute distances / write answers)
for i in range(n):
    while stack and nums[i] > nums[stack[-1]]:   # new item beats the waiting top
        j = stack.pop()
        answer[j] = i - j        # (or nums[i], depending on what's asked)
    stack.append(i)              # i now waits for its own answer
# whatever is left in the stack never found a greater item → keeps the default
```

**Why O(n):** each index is pushed once and popped at most once (amortised, like 3Sum's skip loop).

**Decide 3 things:** store **indexes** or values? Pop on `>` or `>=` (are ties "greater")?
What's the default for items left in the stack at the end?

Problem: #739 Daily Temperatures (do it after Fish).

---

## 3c. Collision / cancellation problems ⭐

**Story clues:** things moving in **two directions** that **meet, fight or cancel**:
fish eating each other (Codility Fish), asteroids exploding (#735), cars, people in a corridor,
"remove adjacent pairs" (#1047), "cancel out" matching items.

**What the stack holds:** the **survivors so far**: things that have been processed and are
still alive, **waiting** in case a later item crashes into them.

**The shape of the solution:**
1. Go through the items **left → right**.
2. A new item looks at the **top** of the stack (the most recent survivor), because that's the one
   it would meet **first**.
3. A **fight loop** (`while`): as long as the newcomer and the top actually meet,
   decide who loses; the loser disappears (pop the top, or the newcomer dies and the loop stops).
4. If the newcomer is still alive at the end of the loop → push it (it's now a survivor).
5. The answer is usually built from **what's left in the stack** (+ anything you counted separately).

**Questions to answer for each problem (write them down before coding):**
- **Which pairs ever meet?** (Directions matter: two items moving the same way never meet,
  and items moving **apart** never meet. Work out which order + directions = a meeting.)
- Who wins a fight? What about a **tie** (both disappear? neither?)
- Does every item need to go on the stack, or only the ones that can still meet someone later?
- What's the final answer: the stack's size, its contents, or a separate counter?

**Traps:** the `while` must check `stack` is non-empty **and** that the two actually meet;
the newcomer may need a "still alive?" flag; don't forget items that were never pushed but survived.

**⚠️ What confused me in Fish: two questions mixed into one.** Keep them **separate**:
1. **Do they MEET?** → only direction + order. (Only `→` on the left with `←` on the right meet;
   same direction never meet; `←` then `→` move apart.)
2. **Who SURVIVES the meeting?** → only size.

```
alive = True
while stack and (top is →) and (new is ←):     # question 1 only: do they meet?
    if new is bigger:                           # question 2 only: who survives?
        pop the top                             # top dies; keep fighting the next one
    else:
        alive = False                           # new dies
        break                                   # break, NOT continue (continue = infinite loop)
if alive:
    push new
```
General lesson: a **"whether"** (does it happen?) and a **"what"** (what happens then?) go in
**separate checks**, never in one condition.

> Fill in after solving Fish, in my own words: which directions meet, and what my stack held.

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
