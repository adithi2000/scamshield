# A1 — Functions in depth

**Goal:** write clean, pure, type-hinted functions that become ScamShield's text utilities. **Time:** \~3 hours · **Output:** `scamshield/text_utils.py`

---

## 1. Setup (15 min)

- [x] Open `d:\my-own-project` in VS Code; turn off AI autocomplete

- [ ] Create and activate a virtual environment

- [ ] Create `scamshield/__init__.py` (empty)

- [x] Create `.gitignore` ignoring `venv/`, `.env`, `__pycache__/`

## 2. Concepts (45 min)

Look these up, then try each one in a scratch file (`practice/a1_scratch.py`).

<table dir="ltr" style="min-width: 75px;">
<colgroup><col style="min-width: 25px;"><col style="min-width: 25px;"><col style="min-width: 25px;"></colgroup><tbody><tr><th dir="ltr"><p dir="ltr">Concept</p></th><th dir="ltr"><p dir="ltr">What to understand</p></th><th dir="ltr"><p dir="ltr">Where to look</p></th></tr><tr><td dir="ltr"><p dir="ltr">Pure function</p></td><td dir="ltr"><p dir="ltr">Same input gives the same output; changes nothing outside itself</p></td><td dir="ltr"><p dir="ltr">Search: "pure function python"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/c/pure-functions/">https://www.geeksforgeeks.org/c/pure-functions/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr">Default arguments</p></td><td dir="ltr"><p dir="ltr">How they work, and the <strong>mutable default trap</strong> (<code>def f(x=[])</code>)</p></td><td dir="ltr"><p dir="ltr">Tutorial §4.8.1; search "python mutable default argument" </p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/default-arguments-in-python/">https://www.geeksforgeeks.org/python/default-arguments-in-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr"><code>*args</code> / <code>**kwargs</code></p></td><td dir="ltr"><p dir="ltr">Accepting any number of positional / keyword arguments</p></td><td dir="ltr"><p dir="ltr">Tutorial §4.8.3–4.8.4 -&gt; args = tuples<br>kwargs = dict</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/args-kwargs-python/">https://www.geeksforgeeks.org/python/args-kwargs-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr">Type hints</p></td><td dir="ltr"><p dir="ltr">Annotating parameters and return types (<code>list[str]</code>, <code>dict[str, int]</code>)</p></td><td dir="ltr"><p dir="ltr">Search: "python type hints"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/type-hints-in-python/">https://www.geeksforgeeks.org/python/type-hints-in-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr">Scope (LEGB)</p></td><td dir="ltr"><p dir="ltr">Local → Enclosing → Global → Built-in lookup order</p></td><td dir="ltr"><p dir="ltr">Search: "python LEGB rule"<br><strong>The Four Scopes in Order</strong></p><ul class="tight" data-tight="true" dir="ltr"><li dir="ltr"><p dir="ltr"><strong>Local (L):</strong> Names defined inside the current function or lambda expression, including its parameters. Python always checks this innermost scope first. [<a target="_blank" rel="noopener noreferrer" href="https://www.youtube.com/watch?v=aFTYNBYQY7E">1</a>, <a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/scope-resolution-in-python-legb-rule/">2</a>]</p></li><li dir="ltr"><p dir="ltr"><strong>Enclosing (E):</strong> Names defined in the local scope of any outer (enclosing) functions when functions are nested. Python searches from the nearest enclosing function outward. [<a target="_blank" rel="noopener noreferrer" href="https://realpython.com/python-scope-legb-rule/">1</a>, <a target="_blank" rel="noopener noreferrer" href="https://www.w3schools.com/python/python_scope.asp">2</a>, <a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/scope-resolution-in-python-legb-rule/">3</a>]</p></li><li dir="ltr"><p dir="ltr"><strong>Global (G):</strong> Names defined at the top level of a script or module, outside all functions and classes. [<a target="_blank" rel="noopener noreferrer" href="https://towardsdatascience.com/what-is-the-python-legb-rule-why-it-is-important-1fdcfecfd62f/">1</a>, <a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/scope-resolution-in-python-legb-rule/">2</a>]</p></li><li dir="ltr"><p dir="ltr"><strong>Built-in (B):</strong> Predefined names automatically loaded by Python, such as <code>len()</code>, <code>print()</code>, <code>Exception</code>, and <code>True</code></p></li></ul></td></tr><tr><td dir="ltr"><p dir="ltr">Comprehensions</p></td><td dir="ltr"><p dir="ltr">List / dict / set in one expression</p></td><td dir="ltr"><p dir="ltr">Tutorial §5.1.3</p></td></tr></tbody>
</table>

Tutorial = [docs.python.org/3/tutorial](http://docs.python.org/3/tutorial)

<https://www.geeksforgeeks.org/python/python-string-methods/>

<https://www.w3schools.com/python/python_regex.asp>

<https://docs.python.org/3/tutorial/datastructures.html>

<https://www.geeksforgeeks.org/python/python-dictionary-methods/>

<https://dbader.org/blog/python-lambda-functions>

<https://docs.python.org/3/library/collections.html#collections.Counter>

To match a regex pattern only when it is not preceded or followed by another pattern, use **negative lookarounds**.

- **Negative Lookahead** `(?!...)`. Ensures the target pattern is not followed by a specific pattern (e.g., `apple(?! pie)`).
- **Negative Lookbehind** `(?<!...)`. Ensures the target pattern is not preceded by a specific pattern (e.g., `(?<!black )cat`).
- **Combined Usage**. Place lookbehind before and lookahead after your target using the format `(?<!before)target(?!after)`.
- **Zero-Width Matching**. Lookarounds check surrounding text without including those characters in your final matched output.
- **Fixed-Length Rule**. Python's built-in `re` module requires lookbehinds to have a fixed length (no `*` or `+` quantifiers), whereas the third-party `regex` library supports variable lengths.

If you have a specific **target pattern** and **excluded prefixes or suffixes**, share them and I can write the exact regex for you.

In regular expressions, **character classes** (also called character sets) define a group of characters that can match a single position in your text.

Here is a summary of the different ways to write character classes:

**1. Custom Character Classes** `[...]`

- **Standard Set** `[abc]`. Matches any single character listed inside the brackets (`a`, `b`, or `c`).
- **Character Ranges** `[a-z]`. Uses a hyphen to match any character within a range, such as `[A-Z]` for uppercase letters or `[0-9]` for digits.
- **Combined Ranges** `[a-zA-Z0-9_]`. Combines multiple ranges and individual characters into a single check.
- **Negated Set** `[^abc]`. Places a caret `^` right after the opening bracket to match any single character **except** those listed inside.

**2. Shorthand Character Classes**

- **Digits** `\d`. Matches any single digit, equivalent to `[0-9]`.
- **Non-Digits** `\D`. Matches any character that is not a digit, equivalent to `[^0-9]`.
- **Word Characters** `\w`. Matches any letter, digit, or underscore, equivalent to `[a-zA-Z0-9_]`.
- **Non-Word Characters** `\W`. Matches any punctuation, symbol, or space, equivalent to `[^a-zA-Z0-9_]`.
- **Whitespace** `\s`. Matches spaces, tabs, and line breaks (`[ \t\n\r\f\v]`).
- **Non-Whitespace** `\S`. Matches any visible character that is not whitespace.

**3. Special & Boundary Classes**

- **Wildcard** `.`. Matches any single character except a newline (`\n`).
- **Word Boundary** `\b`. Matches the invisible position between a word character (`\w`) and a non-word character (`\W`), useful for matching whole words.
- **Non-Word Boundary** `\B`. Matches any position that is not a word boundary.

**4. POSIX Character Classes**

Some regex engines (like grep, sed, or PCRE, though **not** Python's built-in `re` module) use named bracket expressions:

- `[[:alpha:]]`. Matches any alphabetic character.
- `[[:digit:]]`. Matches any numeric digit.
- `[[:alnum:]]`. Matches any alphanumeric character.
- `[[:punct:]]`. Matches any punctuation character.

If you are trying to match a specific type of text (like **<u>emails</u>**, **<u>phone numbers</u>**, or **<u>custom IDs</u>**), let me know the format and I can combine these classes into a working regex for you.

To indicate that a string does **not start with** a specific pattern, **combine the start-of-string anchor (**`^`**) with a negative lookahead (**`(?!...)`**)**.

**Core Syntax**

- `^(?!pattern)`. Asserts that at the very beginning of the string (`^`), the upcoming characters do not match `pattern`.

**Common Examples**

- **Match lines not starting with a word**.
  - Pattern: `^(?!Error).*`
  - Matches `"Warning: low disk"`
  - Ignores `"Error: file not found"`
- **Match strings not starting with a number**.
  - Pattern: `^(?!\d).*`
  - Matches `"Item123"`
  - Ignores `"123Item"`
- **Match strings not starting with specific prefixes (OR logic)**.
  - Pattern: `^(?!(?:http|https)://).*`
  - Matches `"example.com"`
  - Ignores `"http://example.com"` and `"https://example.com"`

**Python Example**

Note that in Python, if you are checking a multi-line string line by line, you should pass the `re.MULTILINE` (`re.M`) flag so `^` checks the start of every line rather than just the start of the whole string.

**python**

```
import re

logs = """INFO: Server started
DEBUG: Checking connection
ERROR: Database failed
INFO: Retrying"""

# Match all lines that do NOT start with "DEBUG"
pattern = r"^(?!DEBUG).*"

valid_logs = re.findall(pattern, logs, flags=re.MULTILINE)
print(valid_logs)
# Output: ['INFO: Server started', 'ERROR: Database failed', 'INFO: Retrying']
```

Use code with caution.

If you are filtering **multi-line text**, **file names**, or **URLs**, share the exact prefixes you want to exclude and I can adjust the regex for you.

IMPORTANT:

Without parentheses `(?:...)`, the regex engine splits your pattern at every `|` into **four completely separate rules**:

1. `(?<!\w)otp`. Checks that nothing precedes `otp`, **but ignores what comes after it** (so `otps` or `otp123` will match).
2. `pin`. Has **no lookarounds at all**, so it matches inside words like `spinach`, `pineapple`, or `pinning`.
3. `password`. Has **no lookarounds at all**, so it matches inside `passwords` or `mypassword`.
4. `cvv(?!\w)`. Checks that nothing follows `cvv`, **but ignores what comes before it** (so `mycvv` or `123cvv` will match).

In regular expressions, `[]`, `(?:)`, and `()` serve completely different purposes—one matches **single characters**, while the other two group **full patterns or words**.

Here is the exact difference between the three:

| **Syntax** | **Name** | **Purpose** | **Example** |
| --- | --- | --- | --- |
| `[...]` | **Character Class** | Matches **one single character** from the set inside the brackets. | `[abc]` matches `"a"`, `"b"`, or `"c"` (only 1 character). |
| `(...)` | **Capturing Group** | Groups multi-character patterns together **and saves** the matched text in memory for later use. | `(otp|pin)` matches `"otp"` or `"pin"` and stores it in group 1. |
| `(?:...)` | **Non-Capturing Group** | Groups multi-character patterns together **without saving** the match in memory. | `(?:otp|pin)` matches `"otp"` or `"pin"` faster and cleaner without creating a group. |

**1. Square Brackets** `[...]` **(Single Character Only)**

Square brackets treat everything inside as a list of individual characters, not words.

- **How it works**. `[otp]` does **not** match the word `"otp"`. It matches a single letter: either `'o'`, `'t'`, or `'p'`.
- **When to use it**. Use `[]` when you want to allow multiple choices for a **single character slot**, like `[0-9]` for one digit or `[₹$]` for either currency symbol.

**2. Parentheses** `(...)` **(Capturing Group)**

Parentheses group whole words or sequences so quantifiers (`+`, `*`, `?`) or OR operators (`|`) apply to the entire sequence. They also **capture (extract)** the matched piece of text.

- **How it works**. In Python, if you run `re.findall(r"(otp|pin): (\d+)", "otp: 1234")`, it extracts the captured groups as a tuple: `[('otp', '1234')]`.
- **When to use it**. Use `()` when you want to **extract specific parts** of a match or reference them later (backreferences like `\1`).

**3. Non-Capturing Parentheses** `(?:...)` **(Grouping Only)**

Non-capturing groups work just like `()`, except they tell the regex engine: *"Group these words together for logic, but don't save them separately."*

- **How it works**. Using `(?:otp|pin)` lets the `|` apply to both words without cluttering your `re.findall()` output with extra group tuples.
- **When to use it**. Use `(?:...)` whenever you only need parentheses to apply `|`, `?`, `+`, or lookarounds to multiple words—like in `r"\b(?:otp|pin|password)\b"`.

Would you like to see a Python example showing how `re.findall()` behaves differently with `(...)` versus `(?:...)`?

## 3. Exercise (1 hour)

Create `scamshield/text_utils.py` with these three functions.

### `clean_text(text: str) -> str`

- Lowercase the text
- Strip spaces at the start and end
- Collapse several spaces into one

### `extract_signals(text: str) -> dict[str, bool]`

Return a dict with at least:

- `has_url`: contains `http`, `www.` or a short link like `bit.ly`
- `has_otp_word`: mentions otp / pin / password / cvv
- `has_amount`: mentions money (`rs`, `₹`, `inr` followed by a number)
- `has_urgency`: words like urgent / immediately / blocked / suspended / today

Use `clean_text` inside it (functions calling functions).

### `word_counts(messages: list[str]) -> dict[str, int]`

- Count how often each word appears across all messages
- Clean every message first

### Rules

- [x] All three are **pure**: no `print` inside, no global variables changed

- [x] Every function has type hints and a one-line docstring

- [x] Use at least one comprehension where it makes the code clearer

- [x] At the bottom, inside an `if __name__ == "__main__":` block, try the functions on 5 messages you wrote (one normal, one with a URL, one with "Rs. 5000", one with "OTP", one with messy spacing / CAPS)

### Stretch (optional)

- Add a `top_words(counts: dict[str, int], k: int = 5) -> list[tuple[str, int]]` function
- Let `extract_signals` accept extra keyword lists through `**kwargs`

## 4. DSA (30 min)

- [ ] **Two Sum** (LeetCode #1): try for 25 minutes before looking at any hint

- [ ] Write down the time and space complexity of the brute-force and hashmap approaches

- [ ] Save your solution in `dsa/two_sum.py` with the complexity as a comment

## 5. Check yourself (answer in `LEARNING_LOG.md`)

1. Why is a pure function easier to test?
2. What goes wrong with `def add_msg(msg, inbox=[])`, and how do you fix it?
3. Inside a function, you assign to a variable that also exists globally. Which one changes, and why?
4. When does a comprehension make code *harder* to read?
5. How is Two Sum's hashmap idea related to `word_counts`?

## 6. Wrap up (15 min)

- [ ] 3 lines in `LEARNING_LOG.md`: learned / confused / question for Claude

- [ ] `git add` + `git commit -m "A1: text utils + Two Sum"`

---

**Done when:** all three functions work on your 5 test messages, the checklist is ticked, and you can answer the 5 questions without notes.