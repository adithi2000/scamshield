# Regex cheat sheet (Python `re`)

Always write patterns as **raw strings**: `r"\bpin\b"`. Without the `r`, Python
handles `\b` as a backspace character before regex ever sees it.

---

## 1. `\w` vs `\b`: the big one

| | `\w` | `\b` |
|---|---|---|
| What it is | A **character** | A **position** (zero-width) |
| Matches | One letter, digit or `_` | The gap *between* a word char and a non-word char (or the start/end of the text) |
| Consumes text? | Yes, 1 character | No, it matches **nothing**, it just checks *where* you are |

Picture the gaps in `"my pin!"`:
```
 | m y |   | p i n | !
 ^     ^   ^       ^
 \b    \b  \b      \b      ← boundaries: word char on one side, non-word on the other
```
- `\w` matches `m`, `y`, `p`, `i`, `n` (each one separately).
- `\b` matches the 4 marked gaps.

**Key rule:** a `\b` needs a word character on **one** side and a non-word character on the
other. Between two non-word characters (e.g. a space and `₹`, or a space and `$`) there is
**no** boundary, so `\b` placed before a symbol usually fails.

```python
re.search(r"\bpin\b", "spin")       # None  (no boundary between s and p)
re.search(r"\bpin\b", "my pin!")    # match "pin"
re.search(r"\w+", "hi there")       # match "hi" (one or more word chars)
```

---

## 2. Character classes (each matches ONE character)

| Token | Matches | Opposite |
|---|---|---|
| `\d` | digit `0–9` | `\D` non-digit |
| `\w` | letter, digit, `_` | `\W` anything else (space, `!`, `₹`, `$`, …) |
| `\s` | whitespace (space, tab, newline) | `\S` non-whitespace |
| `.` | **any** character except newline | — |
| `[abc]` | one of `a`, `b`, `c` | `[^abc]` anything except those |
| `[a-z0-9]` | a range | |

⚠️ `\W` already includes `\s` and `.`, so `[\W\s.]` is the same as `\W`.

---

## 3. Quantifiers (how many of the thing just before)

| Token | Meaning | Example | Matches |
|---|---|---|---|
| `?` | 0 or 1 (optional) | `https?` | `http`, `https` |
| `*` | 0 or more | `\s*` | nothing, `" "`, `"   "` |
| `+` | 1 or more | `\d+` | `5`, `5000` |
| `{n}` | exactly n | `\d{6}` | a 6-digit OTP |
| `{n,m}` | n to m | `\d{4,6}` | 4–6 digits |

- A quantifier applies only to the **single item right before it**: `https?` makes only the `s` optional.
- To repeat a group, wrap it: `(?:ab)+` matches `ab`, `abab`, …
- `*` and `+` are **greedy** (they grab as much as possible). Add `?` to make them lazy: `.*?`

---

## 4. Anchors (positions, like `\b`)

| Token | Meaning |
|---|---|
| `^` | start of the text |
| `$` | end of the text |
| `\b` | word boundary |
| `\B` | NOT a word boundary |

⚠️ `$` is an **anchor**. To match a dollar sign, write `\$`.

---

## 5. Alternation `|` and groups

`|` = OR, and it has the **lowest priority**: it splits the whole pattern unless it's inside brackets.

```
\botp|pin\b       →   (\botp)  OR  (pin\b)          ← boundaries don't cover both
\b(?:otp|pin)\b   →   \b ( otp OR pin ) \b          ← correct
http|s            →   "http" OR any "s"             ← almost never what you want
```

| Syntax | Groups? | Remembers the match? | Use when |
|---|---|---|---|
| `( … )` | ✅ | ✅ capturing → `m.group(1)` | you need to know *what* matched |
| `(?: … )` | ✅ | ❌ non-capturing | you only need grouping |
| `(?P<name> … )` | ✅ | ✅ by name → `m.group("name")` | readable captures |

- Alternatives are tried **left to right**, so put longer ones first: `(?:https|http)`.
- Count your brackets: an unclosed `(` gives `missing ), unterminated subpattern at position N`.

---

## 6. Lookarounds (check without consuming)

| Syntax | Name | Meaning |
|---|---|---|
| `(?=X)` | lookahead | X must come next |
| `(?!X)` | negative lookahead | X must **not** come next |
| `(?<=X)` | lookbehind | X must come just before |
| `(?<!X)` | negative lookbehind | X must **not** come just before |

⚠️ The `<` goes **right after `?`**: it's `(?<!`, not `(?!<` (that's a lookahead looking for a `<` character).
Usually `\b` is simpler and enough.

---

## 7. Escaping special characters

These have special meanings, so put a `\` before them to match them literally:
```
.  ^  $  *  +  ?  {  }  [  ]  \  |  (  )
```
- `bit\.ly`, `www\.`, `\$50`, `\(optional\)`
- Unescaped `.` matches *any* character: `bit.ly` would also match `bitxly`.

---

## 8. Python `re` functions and what they return

| Function | Returns | When nothing matches |
|---|---|---|
| `re.search(p, s)` | first `Match` anywhere | `None` |
| `re.match(p, s)` | `Match` only at the **start** | `None` |
| `re.fullmatch(p, s)` | `Match` only if the **whole** string matches | `None` |
| `re.findall(p, s)` | `list` of all matches | `[]` (empty list, **not** `None`) |
| `re.finditer(p, s)` | iterator of `Match` objects | empty iterator |
| `re.sub(p, repl, s)` | new string with replacements | the original string |
| `re.split(p, s)` | list of pieces | `[s]` |

- `findall` with capturing groups returns the **groups** (tuples if more than one), not the whole match.
- A yes/no check is simply: `bool(re.search(p, s))` or `re.search(p, s) is not None`.

Working with a `Match` object:
```python
m = re.search(r"(rs|inr)\s*(\d+)", "pay rs 500")
m.group(0)   # 'rs 500'  (whole match)
m.group(1)   # 'rs'
m.group(2)   # '500'
m.start(), m.end()   # positions
```

---

## 9. Flags

| Flag | Effect |
|---|---|
| `re.IGNORECASE` / `re.I` | case-insensitive (alternative to lowercasing first) |
| `re.MULTILINE` / `re.M` | `^` and `$` match at every line |
| `re.DOTALL` / `re.S` | `.` also matches newline |
| `re.VERBOSE` / `re.X` | allows spaces + comments inside the pattern |

```python
re.search(r"\botp\b", "Your OTP", re.I)     # match
```

Compile patterns you reuse often:
```python
OTP_RE = re.compile(r"\b(?:otp|pin)\b")
OTP_RE.search(text)
```

---

## 10. Traps I've hit (from my own bugs)

| Bug | Why | Fix idea |
|---|---|---|
| `"spin"` matched `pin` | `(?!<\w)` was a typo for `(?<!\w)` | use `\b…\b` |
| `Rs` never matched | text was lowercased, pattern wasn't | lowercase the pattern or use `re.I` |
| `$` didn't match a dollar sign | `$` = end-of-text anchor | `\$` |
| `₹500` didn't match | `\b` before a symbol: no boundary between space and `₹` | put `\b` only on the word-style options: `(?:\b(?:rs\|inr)\|₹)` |
| `has_url` always True | `findall` returns `[]`, never `None` | use `search`, or `bool(list)` |
| `str.find` returned -1 and counted as True | `-1` is truthy; `find` returns `0` at the start | use `in` for "contains" |
| Crash: unterminated subpattern | a missing `)` | count the brackets |

---

## Practice tip
Test patterns quickly in a scratch file with a list of tricky inputs, and
**predict the result before running**. Include inputs that *should not* match.
