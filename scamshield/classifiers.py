from abc import ABC,abstractmethod
import re
from scamshield.models import Message,Prediction


INTENT_KEYWORDS = {
    # steal_otp was a overlap , now signals will do them
    "steal_otp": {"share":0.8, "give":0.8},
    "phishing_link":        {"verify": 0.8, "login": 0.5, "kyc": 0.65, "reactivate": 0.7, "unlock": 0.5, "update kyc": 1.0},
    "fake_payment_request": {"pay": 0.3, "transfer": 0.4, "send money": 0.6, "scan qr": 0.8, "collect request": 0.9, "fee": 0.4},
    "prize_lottery_scam":   {"lottery": 0.8, "prize": 0.6, "won": 0.3, "winner": 0.5, "reward": 0.4, "cashback": 0.4},
}

INTENT_DECISION = {
    "has_url and phishing_link" : ('phishing_link','BLOCK',"Link plus account/KYC words: bank or personal details could be stolen"),
    "has_otp_words and pay_request" : ('fake_payment_request','BLOCK','OTP/PIN plus a request to pay: possible payment scam'),
    "has_amount and prize_scam": ("prize_lottery_scam",'BLOCK',"Prize words plus an amount: possible fake lottery or money laundering scam"),
    # --- new combinations (intent = label, details go in the reason) ---
    "has_otp_words and has_urgency": ("steal_otp", "BLOCK", "Asks for OTP/PIN under time pressure"),
    "has_otp_words and steal_otp": ("steal_otp", "BLOCK", "Asks to share/give an OTP/PIN"),
    "has_otp_words and has_url": ("phishing_link", "BLOCK", "Link plus OTP/PIN request, likely a fake login page"),
    "has_url and has_urgency": ("phishing_link", "BLOCK", "Link plus urgent threat"),
    "has_url and prize_scam": ("prize_lottery_scam", "BLOCK", "Prize or reward claim with a link"),
    "has_url and pay_request": ("fake_payment_request", "BLOCK", "Payment request with a link"),
    # --- negation: genuine OTP alert with a do-not-share warning ---
    "has_otp_words and has_safety_check": ("otp_alert", "ALLOW", "OTP alert with a do-not-share warning"),
    # --- single strong signals: warn only (could be genuine) ---
    "has_otp_words only": ("steal_otp", "WARN", "Mentions OTP/PIN, could be a genuine OTP alert"),
    "prize_scam only": ("prize_lottery_scam", "WARN", "Prize or reward words, could be a real promotion"),
    "has_otp_words and prize_scam": ("prize_lottery_scam", "BLOCK", "Prize or reward words, could be a real promotion")

}


class BaseClassifier(ABC):
    def __init__(self,name:str):
        self.name = name

    @abstractmethod
    def predict(self, message: Message) -> Prediction:
        pass

    def predict_batch(self, messages: list[Message]) -> list[Prediction]:
        return [self.predict(message) for message in messages]


class KeywordClassifier(BaseClassifier):

    def _check_intent(self,message:str) -> dict[str,float]:
        result = {}
        for checks,keywords in INTENT_KEYWORDS.items():
            confidence = 0
            for key in keywords:
                if re.search(rf"\b(?:{key})\b",message):
                    confidence = max(confidence,INTENT_KEYWORDS[checks][key])
            result[checks] = confidence
        return result
                

    def predict(self, message: Message) -> Prediction:
        text = message.cleaned()
        signals = message.signals()
        has_url = signals.get('has_url')
        has_otp_words = signals.get('has_otp_words')
        has_amount = signals.get('has_amount')
        has_urgency = signals.get('has_urgency')
        has_safety_check = signals.get('has_safety_check')

        keyword_intent = self._check_intent(text)
        phishing_link = keyword_intent["phishing_link"]
        pay_request = keyword_intent["fake_payment_request"]
        prize_scam = keyword_intent["prize_lottery_scam"]
        steal_otp = keyword_intent["steal_otp"]

        intent = ''
        decision = 'ALLOW'
        confidence = 0
        reason = "nothing to worry"


        if has_url and phishing_link:
            intent, decision, reason = INTENT_DECISION['has_url and phishing_link']
            confidence = phishing_link
            result = Prediction(intent=intent,decision=decision,confidence=confidence,reason=reason)
            return result

        # --- negation check: must come BEFORE the OTP rules below ---
        # no urgency and no link, so a scam can't hide behind "do not share"
        if has_otp_words and has_safety_check and not has_urgency and not has_url:
            intent, decision, reason = INTENT_DECISION["has_otp_words and has_safety_check"]
            confidence = 0.7
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_otp_words and pay_request:
            intent, decision,reason = INTENT_DECISION["has_otp_words and pay_request"]
            confidence = pay_request
            result = Prediction(intent=intent,decision=decision,confidence=confidence,reason=reason)
            return result

        if has_amount and prize_scam:
            intent, decision,reason = INTENT_DECISION["has_amount and prize_scam"]
            confidence = prize_scam
            result = Prediction(intent=intent,decision=decision,confidence=confidence,reason=reason)
            return result

        if has_otp_words and prize_scam and not has_safety_check:
                    intent, decision,reason = INTENT_DECISION["has_otp_words and prize_scam"]
                    confidence = prize_scam
                    result = Prediction(intent=intent,decision=decision,confidence=confidence,reason=reason)
                    return result

        # --- new combinations (fixed confidences: placeholders to tune later) ---
        if has_otp_words and has_urgency:
            intent, decision, reason = INTENT_DECISION["has_otp_words and has_urgency"]
            confidence = 0.9
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_otp_words and steal_otp:
            intent, decision, reason = INTENT_DECISION["has_otp_words and steal_otp"]
            confidence = steal_otp
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_otp_words and has_url:
            intent, decision, reason = INTENT_DECISION["has_otp_words and has_url"]
            confidence = 0.9
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_url and has_urgency:
            intent, decision, reason = INTENT_DECISION["has_url and has_urgency"]
            confidence = 0.8
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_url and prize_scam:
            intent, decision, reason = INTENT_DECISION["has_url and prize_scam"]
            confidence = max(prize_scam, 0.7)
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if has_url and pay_request:
            intent, decision, reason = INTENT_DECISION["has_url and pay_request"]
            confidence = max(pay_request, 0.7)
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        # --- single strong signals: WARN (checked last, after all combinations) ---
        if has_otp_words:
            intent, decision, reason = INTENT_DECISION["has_otp_words only"]
            confidence = 0.5
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        if prize_scam:
            intent, decision, reason = INTENT_DECISION["prize_scam only"]
            confidence = prize_scam
            return Prediction(intent=intent, decision=decision, confidence=confidence, reason=reason)

        result = Prediction(intent=intent,decision=decision,confidence=confidence,reason=reason)
        return result


class AlwaysAllowClassifier(BaseClassifier):

    def predict(self, message: Message) -> Prediction:
        allow_pred =Prediction(intent="personal_chat",decision='ALLOW',confidence=1.0,reason="baseline: always allow")
        return allow_pred
    
if __name__ == "__main__":
    msg1 = Message("Hi this is Adithi")
    msg2 = Message("Your otp is 4123, do not share with anyone")
    msg3 = Message("You have been selected for a lottery, please share your otp you get on phonepe to 1234567890")
    msg4 = Message("please update kyc, for more details contact your branch")
    msg5 = Message("please update kyc at http://kyc_my_agent_oksbi@gmail.com")

    my_batch=[msg1,msg2,msg3,msg4,msg5]
    keyword=KeywordClassifier("keyword")
    print([i.intent for i in keyword.predict_batch(my_batch)])



            


        




    

