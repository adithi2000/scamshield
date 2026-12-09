import re


OTP_WORDS_PATTERN = r"\b(?:otp|pin|password|cvv)\b"
# ?: group and match to all, | is a lower precedence operator
#?! and ?!< -> negative look ahead and negative look behind 
AMOUNT_PATTERN = r"(?:\b(?:rs|inr)|₹)(\.?)(\s*)\d+"
URGENCY_WORDS = r"\b(?:urgent|immediately|blocked|suspended|today)\b"
HTTP_PATTERN = r"\b(?:(https?://)|(www\.)|(bit\.ly))\b"

def clean_text(text : str) -> str:
    """Lowercase the text, trim both ends, and collapse all whitespace to single spaces."""
    cleaned = text.strip().lower().split()
    cleaned = " ".join(cleaned)
    return cleaned

def extract_signals(text: str)-> dict[str, bool]:
    """Return which scam signals (URL, OTP words, amount, urgency) appear in the text."""
    cleaned_text = clean_text(text)
    keys = ["has_url","has_otp_words","has_amount","has_urgency"]
    patterns = [HTTP_PATTERN,OTP_WORDS_PATTERN,AMOUNT_PATTERN,URGENCY_WORDS]
    checks = {keys[i]: True if re.search(patterns[i],cleaned_text) else False for i in range(len(keys))}
    return checks

def word_counts(messages: list[str]) -> dict[str, int]:
    """Count how often each word appears across all messages, after cleaning them."""
    words = []
    word_count={}
    for message in messages:
        m = clean_text(message)
        words.extend(m.split())
    for word in words:
        x=word_count.get(word,0)
        word_count[word] = x+1
    return word_count

    


if __name__=="__main__":
   pass
