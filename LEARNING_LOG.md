# Learning Log

One entry per lesson: what I learned, what confused me, questions.

---

## A3: Inheritance and abstract classes (Dec 12, 2026)

### Built
- `BaseClassifier(ABC)` with abstract `predict` and a concrete `predict_batch` that every subclass inherits.
- `KeywordClassifier`: signal and keyword-weight rules → intent, decision, confidence, reason.
- `AlwaysAllowClassifier`: the dumb baseline (always ALLOW).
- A new signal, `has_safety_check` (negation: "do not share", "never asks"), so genuine OTP alerts get ALLOW.

### Learned
- `ABC` + `@abstractmethod`: the base class defines the rule ("every classifier must have `predict`"), and subclasses fill it in.
- If a subclass has no `__init__`, it uses the parent's automatically.
- Polymorphism: the same `predict_batch` call works on any classifier.
- Rule order matters: the first `if` that matches returns, so specific rules (like the negation check) must come before general ones.
- Don't mutate the input object (`message.text`). Use `message.cleaned()` instead.
- `key in text` matches inside other words (coffee→fee, repay→pay). Use the regex `\b` for whole words.
- `\b` in a normal string is a backspace. Regex needs `r"..."`, and with a variable, `rf"..."` (both letters).
- A baseline is the score for "doing nothing". A model is only useful if it beats it. Accuracy alone misleads when scams are rare, so recall on scams matters.
- Silent bugs (no error, wrong result) are caught only by tests that expect BLOCK, not only ALLOW.
- Use only fake data (names, phone numbers) in a public repo.

### Confused me
- (fill in)

### Questions for Claude
- (fill in)

### Check yourself (answer in my own words)
1. Difference between an abstract method and a normal method in the base class:
2. Why `predict_batch` is written once in the base class:
3. Polymorphism using my two classifiers:
4. Cascade: inherit from `BaseClassifier`, contain classifiers, or both? (is-a / has-a):
5. The 4 pillars of OOP and where each appears in ScamShield:

### Experiments
1. `BaseClassifier("x")` → error:
2. A subclass without `predict` → what happened:
3. Removing `super().__init__(...)` → what broke:
