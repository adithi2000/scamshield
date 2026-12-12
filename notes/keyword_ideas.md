# Keyword ideas (for C1 taxonomy and C3 rule baseline)

## A. Starter rules for A3 `KeywordClassifier` (small on purpose)

Specific words only; generic words ("send", "now", "call", "today") cause false alarms.
Matching should be on **whole words** of the cleaned text (e.g. `\b...\b` or split into words).

```python
INTENT_KEYWORDS = {
    "steal_otp":            ["otp", "cvv", "mpin", "pin", "password", "verification code"],
    "phishing_link":        ["verify", "login", "kyc", "reactivate", "unlock", "update kyc"],
    "fake_payment_request": ["pay", "transfer", "send money", "scan qr", "collect request", "fee"],
    "prize_lottery_scam":   ["lottery", "prize", "won", "winner", "reward", "cashback"],
}

INTENT_DECISION = {
    "steal_otp":            "BLOCK",
    "phishing_link":        "BLOCK",
    "fake_payment_request": "BLOCK",
    "prize_lottery_scam":   "WARN",
    "personal_chat":        "ALLOW",   # fallback when nothing matches
}
```

Ideas for using the existing signals too (optional):
- `has_url` + a `phishing_link` keyword → more confident `phishing_link`
- `has_otp_words` already covers `steal_otp`; `has_urgency` can raise confidence

Known weaknesses (on purpose, to be measured in C3): "pin" in normal chat,
"won" in "I won the match", "pay" in "I'll pay you back".

---

## B. Brainstorm from Gemini (raw, not filtered yet)

These are **signal categories**, not intents. Many words are too generic
(now, today, send, share, open, call, bill, update, won, tax) and will cause false alarms.
Use as a starting point in C1/C3 and **measure** which words actually help.

```python
INTENT_WORDS = {
    "otp_and_credentials": [
        "share", "enter", "provide", "confirm", "send", "tell", "read out", "submit",
        "verification code", "security code", "mpin", "passcode", "2fa",
    ],
    "payment_and_amount": [
        "pay", "transfer", "deposit", "send money", "approve", "collect", "scan", "qr",
        "refund", "cashback", "reward", "prize", "lottery", "won", "credited", "debited",
        "fee", "fine", "penalty", "tax",
    ],
    "urgency_and_threat": [
        "urgent", "immediately", "now", "today", "expires", "expire", "deadline",
        "last chance", "final notice", "warning", "blocked", "suspended", "deactivated",
        "frozen", "closed", "terminated", "legal action", "arrest", "police",
    ],
    "link_and_account_action": [
        "click", "tap", "open", "visit", "link", "login", "sign in", "verify", "update",
        "kyc", "pan", "aadhaar", "reactivate", "unlock", "restore", "validate",
    ],
    "impersonation_entities": [
        "bank", "rbi", "income tax", "customs", "parcel", "courier", "fedex", "india post",
        "trai", "sim", "electricity", "bill", "disconnect", "hr", "ceo", "invoice",
    ],
    "callback_and_support": [
        "call", "helpline", "customer care", "support", "toll free", "contact", "dial",
        "speak to", "executive", "agent",
    ],
}
```

Possible uses later:
- `impersonation_entities` → a `category` (bank / courier / govt / employer impersonation)
- `urgency_and_threat` → extend `has_urgency`
- `callback_and_support` → a new signal `asks_to_call`
