# A2 — OOP 1: classes and objects

**Goal:** understand what a class is and build ScamShield's two core data types:
`Message` (what comes in) and `Prediction` (what goes out).
**Time:** ~2 hours · **Output:** `scamshield/models.py`

---

## 1. Concepts (40 min)

| Concept | What to understand | Where to look |
|---|---|---|
| Class vs. object | A class is a **blueprint**; an object (instance) is one thing built from it. `Message` is the class; each SMS is an object. | Tutorial §9.3 "A First Look at Classes" |
| `__init__` | Runs automatically when an object is created; sets up its data | Tutorial §9.3.2 |
| `self` | The object the method is being called on. `msg.signals()` runs `signals(self=msg)` behind the scenes | Tutorial §9.3.5; search "python self explained" |
| Attributes vs. methods | Attributes = data the object holds (`msg.text`); methods = functions that belong to it (`msg.signals()`) | Tutorial §9.3.3 |
| Instance vs. class attributes | Instance: different for each object. Class: shared by all objects (careful with lists!) | Tutorial §9.3.5 |
| `__repr__` | What you see when you print an object. Without it you get `<Message object at 0x...>` | Search: "python __repr__" |
| `@dataclass` | Writes `__init__`, `__repr__` and `__eq__` for you, based on type-hinted fields | Search: "python dataclasses" (docs: `dataclasses` module) |
| Defaults in dataclasses | Simple defaults are fine (`label: str = "unknown"`); lists/dicts need `field(default_factory=list)`. Same trap as mutable default args in A1! | dataclasses docs: `field` |
| `__post_init__` | Runs right after the dataclass `__init__`, a place to **validate** values | dataclasses docs: "Post-init processing" |
| `frozen=True` | Makes objects read-only after creation | dataclasses docs: "Frozen instances" |

**Key insight to understand:** a class keeps **data + the behaviour that uses that data** together.
Right now `extract_signals(text)` is a loose function; a `Message` can have a
`.signals()` method that uses its own text.

## 2. Exercise part 1: the long way (30 min)
In `practice/a2_plain_class.py`, write a **normal class** (no dataclass) called `Message`:
- `__init__` takes `text`, `sender` and an optional `label` (default `None`)
- a `__repr__` that prints something like `Message(sender='VK-SBIBNK', text='Your acc...')`
  (show only the first 20 characters of the text)
- a method `word_count()` that returns how many words the text has
- Create 3 messages, print them, and call `word_count()` on each

**Experiment:** create two `Message` objects with the *same* text and sender.
Is `msg1 == msg2` True or False? Why? (You'll compare this with the dataclass version.) 
Answer is False
print(id(msg1), id(msg4))
    print(msg1 is msg4)
    msg5 = msg1
    print(msg1 == msg5) -> 

False
2009642993376 2009640332960
False
True

https://www.geeksforgeeks.org/python/python-__repr__-magic-method/

## 3. Exercise part 2: the real thing (50 min)
Create `scamshield/models.py` with two **dataclasses**:

### `Message`
- Fields: `text: str`, `sender: str = "unknown"`, `label: str | None = None`
- Method `signals(self) -> dict[str, bool]`: returns the signals for this message
  (**reuse** `extract_signals` from `text_utils`, don't copy its code)
- Method `cleaned(self) -> str`: returns the cleaned text (reuse `clean_text`)

### `Prediction`
- Fields: `intent: str`, `decision: str`, `confidence: float`, `reason: str = ""`
- In `__post_init__`, **validate**:
  - `decision` must be one of `"ALLOW"`, `"WARN"`, `"BLOCK"`, otherwise raise `ValueError`
    with a clear message
  - `confidence` must be between 0 and 1, otherwise raise `ValueError`
- Make it `frozen=True`. A prediction shouldn't change after it's made.
- https://docs.python.org/3/library/dataclasses.html

### In `if __name__ == "__main__":`
- Create 3 `Message`s and print each one plus its `.signals()`
- Create a valid `Prediction` and print it
- Try to create a `Prediction` with `decision="MAYBE"`; catch the error with
  `try/except` and print the message
- Try to change `prediction.confidence = 0.5` and see what happens with `frozen=True`

**Experiment again:** two dataclass `Message`s with the same values: is `==` True now? Why?


: None = None (Type Annotation + Default/Initial Value)

• What it means: Declares that the type is None and assigns None as its value.
• In function signatures: When written as def func(x: None = None):, the parameter becomes optional and defaults to None if the caller omits it.
• In variables or class attributes: When written as status: None = None, it initializes status to None right away while locking its static type to None

A Python dataclass is a class decorator (@dataclass from the built-in dataclasses module) that automatically generates common boilerplate methods—like __init__(), __repr__(), and __eq__()—from type-annotated class fields. It lets you create structured, readable data containers without repetitive setup code while still working like a regular Python class where you can add your own methods. [1, 2, 3, 4] 
## Quick Example

from dataclasses import dataclass, field

@dataclassclass Task:
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)
t = Task("Write docs", tags=["python"])

## Key Features

* Auto-generated methods: Builds __init__, __repr__, and __eq__ automatically (plus optional ordering comparisons or __hash__). [2, 3, 5] 
* Defaults & mutable safety: Supports default values directly, and uses field(default_factory=...) so mutable defaults like lists or dicts aren't shared across instances. [3, 6] 
* Customization options: Supports frozen=True for read-only/immutable instances, __post_init__() for validation or derived values, and helper functions like asdict(), astuple(), and replace(). [1, 3] 
* Full class support: You can still add custom methods, properties, or inheritance just like any standard class. [2] 

For more details, check the [Python dataclasses documentation](https://docs.python.org/3/library/dataclasses.html) or the [Real Python Data Classes Guide](https://realpython.com/python-data-classes/). [1, 2] 
If you tell me what you're building or what you want to do next (such as immutability, field() options, __post_init__, or comparing with NamedTuple or Pydantic), I can give you tailored examples and best practices.




## 4. DSA (30 min)
- [ ] **Two Sum** if it isn't done yet
- [ ] **Contains Duplicate** (LeetCode #217): hint, think "seen before?" (a set)
- [ ] Write the time + space complexity as a comment in each file

## 5. Check yourself (answer in `LEARNING_LOG.md`)
1. In your own words: what is `self`?
2. What did `@dataclass` write for you that you had to write by hand in part 1?
3. Why were two plain-class objects with the same data **not** equal, but dataclass ones were?
4. Why is `Prediction` frozen but `Message` isn't? (There's no single right answer; justify yours.)
5. Why do lists as dataclass defaults need `field(default_factory=list)`? Which A1 concept is this?

## 6. Wrap up
- [ ] `LEARNING_LOG.md`: learned / confused / question for Claude
- [ ] Commit: `feat(models): Message and Prediction dataclasses`

---

**Done when:** `python -m scamshield.models` runs, shows the 3 messages with their signals,
the valid prediction prints, the invalid one is caught with a clear error, and you can
answer the 5 questions without notes.
