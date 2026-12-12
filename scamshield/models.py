from dataclasses import dataclass
from scamshield.text_utils import extract_signals,clean_text

DECISION_WORDS = frozenset(["ALLOW", "WARN", "BLOCK"])
@dataclass
class Message:
    """An incoming message (SMS / email / chat) to be classified."""

    text: str
    sender: str = "unknown"
    label: str | None = None

    def signals(self)-> dict[str,bool]:
        """Return the scam signals (URL, OTP words, amount, urgency) found in this message."""
        return extract_signals(self.text)

    def cleaned(self) -> str:
        """Return this message's text lowercased with whitespace normalized."""
        return clean_text(self.text)

@dataclass(frozen = True)
class Prediction:
    """A classifier's read-only verdict on a message: intent, decision, confidence and reason."""

    intent: str
    decision: str
    confidence: float
    reason: str = ""

    def __post_init__(self):
        """Validate that decision is ALLOW/WARN/BLOCK and confidence is between 0 and 1."""
        if self.decision not in DECISION_WORDS:
            raise ValueError(f"decision {self.decision} not in ALLOW,WARN,BLOCK")
        if self.confidence < 0 or self.confidence > 1:
            raise ValueError(f"confidence {self.confidence} not a number between 0 and 1")
        

if __name__ == "__main__":
    msg = Message(text="hi this is abc")
    msg.cleaned()
    print(msg.signals())