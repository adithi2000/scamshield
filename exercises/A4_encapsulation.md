# A4 — OOP 3: encapsulation and special methods

**Goal:** build a `Dataset` class that holds ScamShield's messages and behaves like a
built-in Python collection: `len(ds)`, `for m in ds`, `ds[0]`, `msg in ds`.
**Time:** ~1–1.5 h · **Output:** `scamshield/dataset.py` + `data/sample_messages.csv`
**Prerequisite:** A3 done (`Message` and `Prediction` import correctly).

---

## 1. Concepts (25 min)

| Concept | What to understand | Where to look |
|---|---|---|
| Encapsulation | Keep an object's data **inside** it and let the outside world use it only through methods. Protects the data from being changed by accident | Search: "encapsulation python" |
| `_private` by convention | A leading underscore (`self._messages`) means "internal, don't touch from outside". Python doesn't enforce it; it's a promise between programmers | Tutorial §9.6 "Private Variables" |
| `@property` | A method you read like an attribute (`ds.intents`, no brackets). Good for computed values or read-only access | Search: "python property decorator" |
| Dunder methods | Make your class work with Python's built-in syntax: `__len__` → `len(x)`, `__iter__` → `for … in x`, `__getitem__` → `x[i]`, `__contains__` → `item in x`, `__repr__` → `print(x)` | Search: "python data model dunder methods" |
| `@classmethod` | A method that receives the **class** (`cls`) instead of an object. Used as an **alternative constructor**: `Dataset.from_csv(path)` | Search: "classmethod vs staticmethod" |
| `@staticmethod` | A plain function that lives in the class because it belongs there logically; gets neither `self` nor `cls` | same search |
| 4 pillars of OOP | **Encapsulation, Abstraction, Inheritance, Polymorphism.** Interview classic | Search: "4 pillars of OOP" |

**Key insight:** dunder methods are why `len()` works on lists, strings **and** dicts. Each class
defines `__len__`. Writing them makes your own class feel built in. Python calls them for you
(you saw that with `__repr__` in A2).

## 2. Data file (10 min)
Create `data/sample_messages.csv` with a header row `text,sender,label` and ~10 messages
**you write yourself**: a mix of scam intents (`steal_otp`, `phishing_link`,
`fake_payment_request`, …) and safe ones (`personal_chat`, `transaction_alert`).
Tip: put the text in double quotes if it contains a comma.

## 3. Exercise (60 min)
Create `scamshield/dataset.py` with a `Dataset` class.

### Storage (encapsulation)
- `__init__(self, messages: list[Message] | None = None)`: store a **copy** of the list in
  `self._messages`. (Why a copy? What would go wrong if the caller later changes their list?
  Why `None` and not `[]` as the default? → your gotchas notes, §1)

### Make it feel built in (dunder methods)
- `__len__` → `len(ds)` gives the number of messages
- `__iter__` → `for msg in ds:` works (hint: you can return an iterator over the internal list)
- `__getitem__` → `ds[0]` gives the first message
- `__contains__` → `msg in ds` works (it uses `Message`'s `__eq__`, which the dataclass wrote for you)
- `__repr__` → something short like `Dataset(10 messages, 4 intents)`

### Useful methods
- `add(self, message: Message) -> None`
- `by_intent(self, intent: str) -> "Dataset"`: a **new** `Dataset` with only that label
  (a list comprehension fits here)
- `label_counts(self) -> dict[str, int]`: how many messages per label
  (hashing pattern from DSA! Unlabelled messages (`None`) can count as `"unlabelled"`)

### Properties
- `intents` (a `@property`): a **sorted list** of the distinct labels (no `None`)

### Loading and saving
- `@classmethod from_csv(cls, path: str) -> "Dataset"`: read the CSV with the `csv` module's
  `DictReader`, build a `Message` per row, and return `cls(messages)`.
  An empty `label` cell should become `None`.
- `to_csv(self, path: str) -> None`: write the messages back out with `DictWriter`.

(Error handling for missing files and bad rows comes in A5. Keep it simple here.)

### In `if __name__ == "__main__":`
- Load `data/sample_messages.csv`, then print the dataset, its length, `ds.intents` and `ds.label_counts()`
- Loop over it and print each message's sender + label
- Print `ds[0]` and `ds[0] in ds`
- Make `scams = ds.by_intent("steal_otp")` and print it
- Save the scams to `data/scams_only.csv` and load it back to check

## 4. Experiments (10 min)
1. Remove `__len__` and call `len(ds)`. What's the error message?
2. Remove `__iter__` but keep `__getitem__`, then loop over `ds`. Does it still work? (Surprise!)
3. Try `ds.intents = ["x"]`. What happens, and why is that useful?

## 5. Check yourself (answer in `LEARNING_LOG.md`)
1. Name the 4 pillars of OOP and point to one example of each in ScamShield
   (`Message`, `Prediction`, `BaseClassifier`, `KeywordClassifier`, `Dataset`).
2. Why store a copy of the list in `__init__`?
3. `from_csv` is a classmethod: why not a normal method or a plain function?
4. When should something be a `@property` instead of a method?
5. Which dunder method makes `msg in ds` work, and what does it rely on in `Message`?

## 6. Wrap up
- [ ] `LEARNING_LOG.md`: learned / confused / question for Claude
- [ ] Commit + push: `feat(dataset): Dataset collection class with CSV load/save`

---

**Done when:** `python -m scamshield.dataset` prints everything in section 3, the saved CSV
loads back with the same messages, and you can answer the 5 questions without notes.
