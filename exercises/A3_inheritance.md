# A3 — OOP 2: inheritance, abstraction, polymorphism ⭐

**Goal:** design the **core interface of ScamShield**. Every model you build later (keyword rules, TF-IDF, Laya, the LLM judge) will be a subclass of one abstract class, so the rest of the system can use any of them the same way. **Time:** \~1–1.5 h (project hour) · **Output:** `scamshield/classifiers.py`

---

## 0. Before you start (5 min)

- [ ] Fix the import on line 2 of `scamshield/models.py` (import through the package name)

- [ ] `python -m scamshield.models` runs without `ModuleNotFoundError`

## 1. Concepts (25 min)

<table dir="ltr" style="min-width: 75px;">
<colgroup><col style="min-width: 25px;"><col style="min-width: 25px;"><col style="min-width: 25px;"></colgroup><tbody><tr><th dir="ltr"><p dir="ltr">Concept</p></th><th dir="ltr"><p dir="ltr">What to understand</p></th><th dir="ltr"><p dir="ltr">Where to look</p></th></tr><tr><td dir="ltr"><p dir="ltr">Inheritance</p></td><td dir="ltr"><p dir="ltr"><code>class Child(Parent)</code>: the child gets the parent's methods and can add or <strong>override</strong> them</p></td><td dir="ltr"><p dir="ltr">Tutorial §9.5 "Inheritance"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/inheritance-in-python/">https://www.geeksforgeeks.org/python/inheritance-in-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr"><code>super()</code></p></td><td dir="ltr"><p dir="ltr">Calls the parent's version of a method, e.g. the parent <code>__init__</code></p></td><td dir="ltr"><p dir="ltr">Search: "python super() explained"</p></td></tr><tr><td dir="ltr"><p dir="ltr">Abstract base class (ABC)</p></td><td dir="ltr"><p dir="ltr">A class that is <strong>only a contract</strong>: it says <em>which</em> methods must exist, not <em>how</em> they work. You can't create an object from it</p></td><td dir="ltr"><p dir="ltr"><code>abc</code> module docs; search "python abc abstractmethod"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://www.geeksforgeeks.org/python/abstract-classes-in-python/">https://www.geeksforgeeks.org/python/abstract-classes-in-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr"></p><p dir="ltr"><code>@abstractmethod</code></p></td><td dir="ltr"><p dir="ltr">Marks a method every subclass <strong>must</strong> implement; forgetting it raises <code>TypeError</code> when you create the object</p></td><td dir="ltr"><p dir="ltr"><code>abc</code> module docs</p></td></tr><tr><td dir="ltr"><p dir="ltr">Polymorphism</p></td><td dir="ltr"><p dir="ltr">The same call (<code>clf.predict(msg)</code>) does different things depending on the object's class</p></td><td dir="ltr"><p dir="ltr">Search: "polymorphism in python"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="http://geeksforgeeks.org/python/polymorphism-in-python/">http://geeksforgeeks.org/python/polymorphism-in-python/</a></p></td></tr><tr><td dir="ltr"><p dir="ltr">Interface / contract</p></td><td dir="ltr"><p dir="ltr">Code that only depends on <code>BaseClassifier</code> works with <strong>any</strong> classifier, including ones that don't exist yet</p></td><td dir="ltr"><p dir="ltr">Search: "program to an interface"</p><p dir="ltr"><strong>Purpose &amp; Role:</strong></p><ul dir="ltr"><li dir="ltr"><p dir="ltr"><strong>Interface (contract/blueprint):</strong> Defines <em>what</em> a class must do (a set of methods) without prescribing how it does it or holding shared state.</p></li><li dir="ltr"><p dir="ltr"><strong>Abstract class:</strong> Defines a partial base for related classes—combining required abstract methods with shared helper methods, default logic, or common attributes.</p></li><li dir="ltr"><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://towardsdev.com/interfaces-en-python-2a7365a9ba14">https://towardsdev.com/interfaces-en-python-2a7365a9ba14</a></p></li></ul></td></tr><tr><td dir="ltr"><p dir="ltr">Composition vs. inheritance</p></td><td dir="ltr"><p dir="ltr">"is-a" (inheritance: a KeywordClassifier <strong>is a</strong> classifier) vs. "has-a" (composition: a Cascade <strong>has</strong> classifiers)</p></td><td dir="ltr"><p dir="ltr">Search: "composition vs inheritance"</p><p dir="ltr"><a target="_blank" rel="noopener noreferrer" href="https://nellychepkem2015.medium.com/composition-vs-inheritance-in-python-2e68fc720d97">https://nellychepkem2015.medium.com/composition-vs-inheritance-in-python-2e68fc720d97</a></p></td></tr></tbody>
</table>

**Key insight:** the cascade in Stage E will just hold a list of `BaseClassifier`s and call `.predict()` on each. It will never need to know whether it's talking to regex rules or a transformer. That's what this design buys you.

## 2. Exercise (60 min)

Create `scamshield/classifiers.py`.

### `BaseClassifier` (abstract)

- Inherits from `ABC`
- `__init__(self, name: str)`: stores the classifier's name
- **Abstract** method `predict(self, message: Message) -> Prediction`
- **Normal** (concrete) method `predict_batch(self, messages: list[Message]) -> list[Prediction]`: calls `self.predict` on each message. Subclasses get this for free, without writing it.

### `KeywordClassifier(BaseClassifier)`

- `__init__`: call the parent's `__init__` with a name (use `super()`)
- Holds rules as a dict: intent → list of keywords, e.g. `steal_otp` → otp / pin / cvv; `phishing_link` → click / verify / login; `fake_payment_request` → pay / send money / upi; and so on. Pick 3–4 intents.
- Holds a mapping intent → decision (`ALLOW` / `WARN` / `BLOCK`) as a constant
- `predict(message)`:
  - look at the message's **cleaned** text (and/or its `.signals()`)
  - pick the intent whose keywords match best (most hits)
  - no hits → intent `"personal_chat"`, decision `"ALLOW"`
  - return a `Prediction` with a simple confidence (e.g. based on the number of hits; keep it between 0 and 1) and a `reason` that says **which keywords matched**

### `AlwaysAllowClassifier(BaseClassifier)`

- A deliberately dumb baseline: always returns intent `"personal_chat"`, decision `"ALLOW"`, confidence 1.0. (Real ML projects compare against trivial baselines like this.)

### In `if __name__ == "__main__":`

- Make 4–5 `Message`s (scam and normal ones)
- Put **both** classifiers in a list and loop over them, calling `predict_batch` the same way for each. This is polymorphism in action.
- Print each classifier's name and its predictions

## 3. Experiments (10 min)

1. Try `BaseClassifier("x")`. What error do you get, and why is that a *good* thing?
2. Make a temporary subclass that **forgets** to define `predict`, and try to create it. What happens?
3. In `KeywordClassifier`, remove the `super().__init__(...)` call. What breaks, and where?

## 4. Check yourself (answer in `LEARNING_LOG.md`)

1. What's the difference between an abstract method and a normal method in the base class?
2. Why is `predict_batch` written once in the base class instead of in every subclass?
3. Explain polymorphism using your own two classifiers.
4. A `Cascade` that uses several classifiers: should it **inherit** from `BaseClassifier`, **contain**classifiers, or both? Explain in "is-a / has-a" terms. (There's an interesting answer here.)
5. Name the 4 pillars of OOP and point to where each one appears in your ScamShield code so far.

## 5. Wrap up

- [ ] `LEARNING_LOG.md`: learned / confused / question for Claude

- [ ] Commit + push: `feat(classifiers): BaseClassifier interface + keyword baseline`

---

**Done when:** `python -m scamshield.classifiers` prints predictions from both classifiers, the three experiments behave as you expected, and you can answer the 5 questions without notes.