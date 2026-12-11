# A3 — OOP 2: inheritance, abstraction, polymorphism ⭐

**Goal:** design the **core interface of ScamShield**. Every model you build later
(keyword rules, TF-IDF, Laya, the LLM judge) will be a subclass of one abstract class,
so the rest of the system can use any of them the same way.
**Time:** ~1–1.5 h (project hour) · **Output:** `scamshield/classifiers.py`

---

## 0. Before you start (5 min)
- [ ] Fix the import on line 2 of `scamshield/models.py` (import through the package name)
- [ ] `python -m scamshield.models` runs without `ModuleNotFoundError`

## 1. Concepts (25 min)

| Concept | What to understand | Where to look |
|---|---|---|
| Inheritance | `class Child(Parent)`: the child gets the parent's methods and can add or **override** them | Tutorial §9.5 "Inheritance" |
| `super()` | Calls the parent's version of a method, e.g. the parent `__init__` | Search: "python super() explained" |
| Abstract base class (ABC) | A class that is **only a contract**: it says *which* methods must exist, not *how* they work. You can't create an object from it | `abc` module docs; search "python abc abstractmethod" |
| `@abstractmethod` | Marks a method every subclass **must** implement; forgetting it raises `TypeError` when you create the object | `abc` module docs |
| Polymorphism | The same call (`clf.predict(msg)`) does different things depending on the object's class | Search: "polymorphism in python" |
| Interface / contract | Code that only depends on `BaseClassifier` works with **any** classifier, including ones that don't exist yet | Search: "program to an interface" |
| Composition vs. inheritance | "is-a" (inheritance: a KeywordClassifier **is a** classifier) vs. "has-a" (composition: a Cascade **has** classifiers) | Search: "composition vs inheritance" |

**Key insight:** the cascade in Stage E will just hold a list of `BaseClassifier`s and call
`.predict()` on each. It will never need to know whether it's talking to regex rules or
a transformer. That's what this design buys you.

## 2. Exercise (60 min)
Create `scamshield/classifiers.py`.

### `BaseClassifier` (abstract)
- Inherits from `ABC`
- `__init__(self, name: str)`: stores the classifier's name
- **Abstract** method `predict(self, message: Message) -> Prediction`
- **Normal** (concrete) method `predict_batch(self, messages: list[Message]) -> list[Prediction]`:
  calls `self.predict` on each message. Subclasses get this for free, without writing it.

### `KeywordClassifier(BaseClassifier)`
- `__init__`: call the parent's `__init__` with a name (use `super()`)
- Holds rules as a dict: intent → list of keywords, e.g.
  `steal_otp` → otp / pin / cvv; `phishing_link` → click / verify / login;
  `fake_payment_request` → pay / send money / upi; and so on. Pick 3–4 intents.
- Holds a mapping intent → decision (`ALLOW` / `WARN` / `BLOCK`) as a constant
- `predict(message)`:
  - look at the message's **cleaned** text (and/or its `.signals()`)
  - pick the intent whose keywords match best (most hits)
  - no hits → intent `"personal_chat"`, decision `"ALLOW"`
  - return a `Prediction` with a simple confidence (e.g. based on the number of hits; keep it between 0 and 1)
    and a `reason` that says **which keywords matched**

### `AlwaysAllowClassifier(BaseClassifier)`
- A deliberately dumb baseline: always returns intent `"personal_chat"`, decision `"ALLOW"`, confidence 1.0.
  (Real ML projects compare against trivial baselines like this.)

### In `if __name__ == "__main__":`
- Make 4–5 `Message`s (scam and normal ones)
- Put **both** classifiers in a list and loop over them, calling `predict_batch` the same way
  for each. This is polymorphism in action.
- Print each classifier's name and its predictions

## 3. Experiments (10 min)
1. Try `BaseClassifier("x")`. What error do you get, and why is that a *good* thing?
2. Make a temporary subclass that **forgets** to define `predict`, and try to create it. What happens?
3. In `KeywordClassifier`, remove the `super().__init__(...)` call. What breaks, and where?

## 4. Check yourself (answer in `LEARNING_LOG.md`)
1. What's the difference between an abstract method and a normal method in the base class?
2. Why is `predict_batch` written once in the base class instead of in every subclass?
3. Explain polymorphism using your own two classifiers.
4. A `Cascade` that uses several classifiers: should it **inherit** from `BaseClassifier`, **contain**
   classifiers, or both? Explain in "is-a / has-a" terms. (There's an interesting answer here.)
5. Name the 4 pillars of OOP and point to where each one appears in your ScamShield code so far.

## 5. Wrap up
- [ ] `LEARNING_LOG.md`: learned / confused / question for Claude
- [ ] Commit + push: `feat(classifiers): BaseClassifier interface + keyword baseline`

---

**Done when:** `python -m scamshield.classifiers` prints predictions from both classifiers,
the three experiments behave as you expected, and you can answer the 5 questions without notes.
