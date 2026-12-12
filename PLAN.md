# ScamShield — Project Plan (beginner → confident ML engineer)

> **Goal:** Build a system that reads a message (SMS / email / chat), works out
> **what it is trying to make the reader do (intent)**, and decides
> **ALLOW / WARN / BLOCK** with a reason.
>
> **The real goal:** go from "I have never written code by hand" to
> "I can build, explain and defend an ML system in an interview."
> The project is the vehicle; **my own skill is the product**.

---

## 0. How I learn (read this first)

### Rules
1. **I type every line myself.** No copy-paste of solutions, and no AI
   autocomplete (turn off Copilot / inline suggestions in VS Code).
2. **Small steps.** Write 5–10 lines, run them, see the output, then continue.
3. **Errors are teachers.** Read the whole error message, especially the *last*
   line and the line number. Try for **20 minutes** before asking for help.
4. **Explain it back.** After each exercise, write 2–3 lines in `LEARNING_LOG.md`:
   what I learned, what confused me, and what I'd do differently.
5. **Commit often.** At least once per session, so my GitHub shows steady progress.

### Who does what
- **Claude = my teacher.** Explains concepts, says what to learn next and why,
  tells me what to look up, sets exercises and quizzes, and reviews my work when I ask.
- **Google + official docs = where I learn the syntax.** I look up how to write it myself.
- **Claude does NOT fix my bugs or write my code** unless I explicitly ask for help.

Each session:
1. Claude teaches the concept: what it is, why it matters, what to look up.
2. I learn the syntax from docs / Google and experiment.
3. I solve the exercise **on my own**, debugging my own errors.
4. When I choose to, I paste my code for review, then we move on.

### The hint ladder (when I'm stuck on an exercise)
I ask for help one rung at a time:
1. **Concept:** "Explain what X is" (no code)
2. **Hint:** "Which function or approach should I look at?"
3. **Pseudocode:** steps in plain English
4. **Review:** "Here's my code, what's wrong / how can it be better?"
5. **Code:** only for a small piece, and only after I've tried. I retype it myself
   and explain it back.

### December 2026: DSA month
For the rest of December, DSA comes first: **~2 h DSA** (learn a pattern, then solve
problems with it) + **~1 h project**. Follow [dsa/ROADMAP.md](dsa/ROADMAP.md).
From January, go back to the rhythm below.

### Daily rhythm (~3 hours a day)
- **~1.5 h:** lesson + exercises (Python, then the project)
- **~45 min:** DSA (starting in week 2, once loops and lists are comfortable)
- **~30 min:** retype today's key ideas from memory + write `LEARNING_LOG.md` + commit
- **Timeline:** ~10 weeks to a project I can demo. I start applying to jobs once
  the repo is on GitHub (around week 3), not when it's finished.

---

## 1. What the system does

```
Input:  "Your SBI account is blocked. Share the OTP sent to you to reactivate: bit.ly/xyz"

Output: {
  "intent":     "steal_otp",              <- the core prediction
  "category":   "bank_impersonation",
  "decision":   "BLOCK",                  <- ALLOW / WARN / BLOCK
  "confidence": 0.94,
  "reason":     "Asks for OTP + urgent threat + shortened link"
}
```

**Intent is the main task.** The decision is worked out from the intent together
with a few extra signals (links, amounts, urgency).

---

## 2. The roadmap at a glance

| Stage | What | Approx. time (at 3 h/day) |
|---|---|---|
| **A** | Python depth: OOP + core concepts (builds real project classes) | week 1 |
| **B** | Working with data: files, pandas, regex, git | week 3 |
| **C** | First ML: dataset + baselines | weeks 4–5 |
| **D** | Transformers: Laya + fine-tuning | weeks 6–7 |
| **E** | LLM judge + decision cascade + RAG + agentic flow | weeks 8–10 |
| **F** | Ship it: API, tests, Docker, README | week 10 |
| **DSA** | Runs alongside every stage: ~1 problem/day from week 2 | the whole time |

---

## STAGE A — Python depth: OOP & core concepts (~1 week)

I already know basic Python. This stage fills the gaps: **OOP and the concepts
interviewers ask about**. Every exercise builds a real ScamShield piece in `scamshield/`.
Learn the syntax from the docs; Claude explains the concepts.

### A0 — Self-check (30 min; skip anything that's easy)
- **Exercise:** read a small list of messages, clean them, count word frequencies
  with a dict, and print the top 5 words. If this takes under 30 minutes, move on.

### A1 — Functions in depth + Pythonic basics
- **Concepts:** pure functions vs. side effects, default arguments (and the
  mutable-default trap), `*args` / `**kwargs`, type hints, scope (LEGB),
  list/dict/set comprehensions.
- **Exercise:** `scamshield/text_utils.py` with `clean_text`, `extract_signals`
  (has_url, has_otp_word, has_amount), and `word_counts`, all pure and type-hinted.

### A2 — OOP 1: classes and objects
- **Concepts:** class vs. object, `__init__`, `self`, instance vs. class attributes,
  methods, `@dataclass`.
- **Exercise:** a `Message` dataclass (text, sender, label) and a `Prediction`
  dataclass (intent, decision, confidence, reason).

### A3 — OOP 2: inheritance, abstraction, polymorphism ⭐
- **Concepts:** inheritance, `super()`, abstract base classes (`abc`),
  polymorphism, the "interface" idea, composition vs. inheritance.
- **Exercise:** an abstract `BaseClassifier` with `predict(message) -> Prediction`,
  and a first concrete `KeywordClassifier`. **Every model in this project
  (rules, TF-IDF, Laya, LLM judge) will later be a subclass of it,** so the
  cascade can treat them all the same way. This is the core design of the project.

### A4 — OOP 3: encapsulation and special methods
- **Concepts:** public vs. `_private` by convention, `@property`, dunder methods
  (`__repr__`, `__str__`, `__eq__`, `__len__`, `__iter__`), `@classmethod` /
  `@staticmethod`, the 4 pillars of OOP (an interview classic).
- **Exercise:** a `Dataset` class that holds messages: `len(dataset)`, looping over it,
  `dataset.by_intent("steal_otp")`, and a `Dataset.from_csv(path)` classmethod.

### A5 — Errors, files and context managers
- **Concepts:** `try / except / else / finally`, custom exceptions, `with` and
  how context managers work, reading/writing CSV + JSON.
- **Exercise:** make `Dataset.from_csv` handle a missing file and bad rows; raise a
  custom `InvalidLabelError` for unknown intents.

### A6 — Iterators, generators, decorators
- **Concepts:** iterables vs. iterators, `yield` and lazy evaluation, decorators
  (functions that wrap functions), `functools.lru_cache`.
- **Exercise:** a generator that yields batches of messages; a `@timer` decorator
  that prints how long `predict` takes.

### A7 — Modules, packages and testing
- **Concepts:** packages, `__init__.py`, imports, `if __name__ == "__main__":`,
  virtual environments, `requirements.txt`, `pytest`.
- **Exercise:** tests for `text_utils`, `Dataset` and `KeywordClassifier`; `pytest` passes.

**Stage A checkpoint:** I can explain the 4 pillars of OOP with my own
ScamShield classes as examples, and `pytest` passes.

---

## STAGE B — Working with data (2–3 weeks)

### B1 — Git properly
- **Learn:** `init`, `add`, `commit`, `log`, `diff`, `branch`, `checkout`,
  `merge`, pushing to GitHub, `.gitignore`, good commit messages.
- **Exercise:** create a branch for each new feature, merge it back, and push to GitHub.
- **Done when:** the repo is on GitHub, and neither `.env` nor `venv/` is in it.

### B2 — Regex
- **Learn:** `re.search`, `re.findall`, character classes, groups, common patterns.
- **Exercise:** extract URLs, phone numbers, money amounts (₹500, Rs. 5,000)
  and 4–6 digit codes from messages.
- **Done when:** my patterns work on 15 tricky examples I wrote.

### B3 — NumPy basics
- **Learn:** arrays, shapes, vectorized operations, dot product, why NumPy is
  faster than Python loops.
- **Exercise:** compute cosine similarity between two word-count vectors, by hand
  with loops and again with NumPy; compare the speed.
- **Done when:** I can explain what a vector and a dot product are.

### B4 — pandas basics
- **Learn:** `DataFrame`, `read_csv`, selecting columns, filtering rows,
  `value_counts`, `groupby`, `apply`, `drop_duplicates`, saving CSV.
- **Exercise:** load the public UCI SMS Spam Collection, look at the class
  balance, average message length per class, and the most common words in spam.
- **Done when:** I can answer 5 questions about the dataset using pandas.

### B5 — Plotting
- **Learn:** matplotlib basics: bar chart, histogram, saving figures.
- **Exercise:** plot message-length distributions for spam vs. ham and save them to `reports/`.

**Stage B checkpoint:** I can load an unfamiliar CSV, clean it, explore it and
summarize it on my own.

---

## STAGE C — First ML: dataset + baselines (4 weeks)

### C1 — Intent taxonomy (no code)
- **Build:** finalize my intents in `config/intents.yaml`: name, description,
  2–3 example messages each, risk level and default decision.
- **Draft list to start from** (merge, split or rename as needed):

  | Intent | What the sender wants | Default |
  |---|---|---|
  | `steal_otp` | Get an OTP / PIN / password | BLOCK |
  | `phishing_link` | Get a click on a fake login/payment link | BLOCK |
  | `fake_payment_request` | Get money sent (UPI collect, "pay to unlock") | BLOCK |
  | `impersonation` | Pose as a bank, govt, courier, family member | BLOCK / WARN |
  | `job_scam` | Fake job, task-based earning, registration fee | BLOCK |
  | `prize_lottery_scam` | "You won", pay a fee to claim | BLOCK |
  | `investment_scam` | Guaranteed returns, crypto, stock tips | WARN / BLOCK |
  | `promotional` | Legit marketing / offers | ALLOW / WARN |
  | `transaction_alert` | Genuine bank / payment notification | ALLOW |
  | `service_notification` | Delivery update, appointment, OTP *I requested* | ALLOW |
  | `personal_chat` | Normal conversation | ALLOW |

- **Learn:** labels must not overlap, and each message fits exactly one intent.
  Note the edge cases (an OTP I requested vs. an OTP being phished).
- **Done when:** a friend could label 10 messages using only my YAML.

### C2 — Building the dataset
- **Build, step by step:**
  1. Hand-write ~10 messages per intent: my "gold" set.
  2. Write a script that calls the Groq / Gemini API to generate more examples per
     intent with variety (Hinglish, typos, different brands, short and long).
     *First learn: what an API is, HTTP requests, API keys, `.env`, `python-dotenv`.*
  3. Clean the data: normalize whitespace, remove duplicates (exact first, then near-duplicates).
  4. Split into train / val / test (70/15/15), stratified by intent.
  5. Keep my hand-written messages as a separate **real-world test set**.
- **Learn:** data leakage, class imbalance, why a test set made only of synthetic
  data gives misleading results.
- **Done when:** `data/processed/{train,val,test}.csv` exist; a script prints the count per intent.

### C3 — Rule-based baseline
- **Build:** use my B2 regex signals plus keyword rules to predict intent.
  Measure accuracy on val.
- **Learn:** what a baseline is and why I always build one first.
- **Done when:** baseline numbers are saved in `reports/results.md`.

### C4 — ML concepts (study week, light coding)
- **Learn:** what "training" means; features vs. labels; train/val/test;
  overfitting; accuracy vs. precision vs. recall vs. F1; macro-F1; confusion matrix.
- **Exercise:** compute precision, recall and F1 **by hand in Python** (no sklearn)
  from a small list of predictions. Then check against sklearn.
- **Done when:** I can explain each metric with a scam example.

### C5 — TF-IDF + Logistic Regression
- **Build:** a scikit-learn pipeline. Train on train, tune on val, report on test.
  Then add my regex signals as extra features and compare.
- **Learn:** TF-IDF (implement a tiny version by hand first!), logistic regression
  intuition, `Pipeline`, hyperparameters.
- **Done when:** a confusion matrix + per-intent F1 are in `reports/`, and I've
  written down which intents get confused and why.

**Stage C checkpoint:** I can explain my whole data pipeline and baseline
results in 3 minutes without notes.

---

## STAGE D — Transformers: Laya + fine-tuning (3–4 weeks)

### D1 — How transformers work (concepts)
- **Learn:** tokens and tokenizers, embeddings, attention (intuition level),
  encoder vs. decoder models (BERT vs. GPT), what ModernBERT improved, what
  **Laya** is (`convaiinnovations/laya`: a ModernBERT-based decision model that
  decides without generating text).
- **Exercise:** tokenize 5 scam messages with a Hugging Face tokenizer and look at the tokens.

### D2 — Laya without training
- **Build:** run Laya (ONNX export) on CPU on my test set, map its outputs to my
  intents, and measure accuracy + speed (ms per message).
- **Done when:** Laya's numbers are in the results table.

### D3 — Fine-tuning on Google Colab
- **Build:** a Colab notebook that fine-tunes ModernBERT-base (and Laya if it fits)
  on my intent data. Save the model.
- **Learn:** training loop, epochs, batch size, learning rate, loss curves,
  early stopping, GPU vs. CPU.
- **Done when:** fine-tuned numbers are in the table; the notebook is saved in `notebooks/`.

> Never train on the laptop (no GPU). Training happens only on Colab.

---

## STAGE E — LLM judge + decision cascade (2–3 weeks)

### E1 — LLM judge
- **Build:** a prompt that returns strict JSON `{intent, decision, reason}`.
  Validate it with Pydantic, retry on bad output, and handle rate limits.
- **Learn:** prompt design, few-shot examples, structured output, latency and cost.

### E2 — Decision layer
- **Build:** `decision.py`: intent + signals + confidence → ALLOW / WARN / BLOCK.
- **Key metric — false-allow rate:** how often a scam gets ALLOW. This is the most
  harmful error, so I optimize for it.

### E3 — Cascade
- **Build:** `cascade.py`: the fast model runs first → if its confidence is below
  the threshold, call the LLM judge → if still unsure, WARN. Tune thresholds on val.
- **Done when:** a report shows the % of messages handled by the fast model vs. the
  LLM, the false-allow rate, and macro-F1.

### E4 — RAG: retrieval-augmented LLM judge
- **Build:** embed every labelled training message (small local embedding model, CPU is fine);
  for a new message, **retrieve the 5 most similar labelled examples** and put them in the
  LLM judge's prompt as context ("here are similar known messages and their intents").
- **Learn:** embeddings, cosine similarity, vector search (do it with NumPy first, then try a
  library like FAISS or Chroma), top-k retrieval (heap pattern from DSA!), prompt context limits.
- **Done when:** the results table compares the LLM judge **with vs. without** retrieval.

### E5 — Agentic flow: the LLM decides which tools to use
- **Build:** give the LLM **tools** it can choose to call before deciding:
  `extract_signals(text)`, `check_url(url)` (e.g. known-bad domain list, shortener detection),
  `lookup_sender(sender)` (known scam senders), `retrieve_similar(text)` (from E4).
  Write the agent loop yourself first (model → tool call → result → model → … → final JSON),
  with a step limit; then optionally rebuild it as a graph with LangGraph.
- **Learn:** tool/function calling, agent loops, state, stopping conditions, cost per message,
  when an agent is worth it vs. a fixed pipeline.
- **Done when:** a few hard messages show the agent's tool calls + reasoning (a trace),
  and the results table includes the agent's accuracy, latency and cost.

---

## STAGE F — Ship it (2–3 weeks)

- **F1 — Evaluation script:** one command runs every approach on the same test set
  and writes `reports/results.md`. Go through 20 mistakes by hand (error analysis).
- **F2 — FastAPI:** a `/classify` endpoint. *First learn: HTTP, JSON, REST basics.*
- **F3 — LRU cache:** **implement it myself** (hashmap + doubly linked list),
  then compare with `functools.lru_cache`.
- **F4 — Streamlit demo:** paste a message, see the verdict.
- **F5 — Docker:** a Dockerfile; `docker run` starts the API.
- **F6 — README:** problem, approach, results table, demo GIF, how to run it,
  what didn't work.

---

## DSA track (runs alongside every stage)

3 problems per week, **easy first**. Write each one in `dsa/` with a comment
on time and space complexity. The rule: try for 25 minutes, then look at a hint, never
the full solution straight away.

| Weeks | Topic | Problems (LeetCode names) | Where it shows up in ScamShield |
|---|---|---|---|
| 1–2 | Big-O basics, arrays | Running Sum, Max Subarray (easy idea), Best Time to Buy Stock | Everywhere |
| 3–4 | Hashmaps & sets | Two Sum, Valid Anagram, Contains Duplicate, Group Anagrams | Word counts, dedup |
| 5–6 | Strings, two pointers | Valid Palindrome, Reverse String, Longest Common Prefix | Text cleaning |
| 7–8 | Sliding window | Best Time to Buy Stock, Longest Substring w/o Repeating | Text windows |
| 9–10 | Stacks & queues | Valid Parentheses, Min Stack | JSON validation |
| 11–12 | Binary search | Binary Search, Search Insert Position | Threshold tuning |
| 13–14 | Linked lists | Reverse Linked List, Merge Two Sorted Lists | LRU cache |
| 15–16 | Heaps | Kth Largest Element, Top K Frequent Elements | Top-k words / scores |
| 17–18 | Trees | Max Depth, Invert Tree, Level Order Traversal | Decision trees |
| 19–20 | Graphs (BFS/DFS) | Number of Islands, Course Schedule | Cascade as a state machine |
| 21–22 | Design | **LRU Cache** | F3 |

---

## Skills checklist (tick these off honestly)

**Python**
- [ ] Write functions with clear inputs and outputs
- [ ] Use lists, dicts and sets confidently
- [ ] Read and write CSV / JSON files
- [ ] Write a class and explain `self`
- [ ] Read a traceback and find the bug myself
- [ ] Write and run pytest tests

**Data & ML**
- [ ] Load, clean and explore data with pandas
- [ ] Explain train/val/test and data leakage
- [ ] Compute precision / recall / F1 by hand
- [ ] Train and evaluate a scikit-learn model
- [ ] Explain how a transformer encoder works (intuition level)
- [ ] Fine-tune a model on Colab
- [ ] Call an LLM API and validate its output

**Engineering**
- [ ] Use git branches and push to GitHub
- [ ] Build a FastAPI endpoint
- [ ] Write a Dockerfile
- [ ] Implement an LRU cache from scratch

---

## Results table (fill in as I go)

| Approach | Macro-F1 | False-allow rate | Latency (ms/msg) | Cost |
|---|---|---|---|---|
| Rules | | | | free |
| TF-IDF + LogReg | | | | free |
| Laya (no training) | | | | free |
| Fine-tuned ModernBERT | | | | free |
| LLM judge | | | | free tier |
| **Cascade** | | | | |

---

## Interview questions I must be able to answer

- Why is intent a better target than just spam / not-spam?
- How did you build the dataset? How did you avoid leakage?
- Why macro-F1 instead of accuracy?
- What is the false-allow rate and why optimize for it?
- Encoder (BERT) vs. decoder (GPT) models: what's the difference?
- What is Laya and how does it decide without generating text?
- Why did fine-tuning help (or not)?
- How does the cascade decide when to call the LLM?
- How would you handle new scam types after deployment? (data drift)
- Walk me through your LRU cache implementation.

---

## Resume bullet (fill in real numbers at the end)

> **ScamShield** — Built a multi-stage scam-message intent classifier (11 intents)
> comparing rules, TF-IDF + LogReg, Laya/ModernBERT (fine-tuned) and an LLM judge;
> designed a confidence-based cascade that cut LLM calls by **X%** while achieving
> **Y** macro-F1 and a **Z%** false-allow rate. Served via FastAPI + Docker.

---

## Ground rules

- I write every line myself. Claude explains, hints and reviews.
- No data, policies or code from my internship.
- Never commit `.env` or API keys.
- I write down what didn't work, not only what did.

## Progress

- [ ] A0 [ ] A1 [ ] A2 [ ] A3 [ ] A4 [ ] A5 [ ] A6 [ ] A7
- [ ] B1 [ ] B2 [ ] B3 [ ] B4 [ ] B5
- [ ] C1 [ ] C2 [ ] C3 [ ] C4 [ ] C5
- [ ] D1 [ ] D2 [ ] D3
- [ ] E1 [ ] E2 [ ] E3
- [ ] F1 [ ] F2 [ ] F3 [ ] F4 [ ] F5 [ ] F6
