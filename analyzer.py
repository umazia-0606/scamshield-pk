import re
from rules import RULES


def _found(pattern: str, text: str) -> bool:
    # Normal words: poora lafz match ho ("pin" ab "spinning" mein nahi milega)
    if pattern[0].isalnum() and pattern[-1].isalnum():
        return re.search(r"(?<!\w)" + re.escape(pattern) + r"(?!\w)", text) is not None
    # Links (.xyz, www.) aur khaas patterns: seedha dhoondein
    return pattern in text


def analyze(message: str, rules=RULES) -> dict:
    text = message.lower()
    score = 0
    reasons = []

    for name, patterns, points in rules:
        matched = [p for p in patterns if _found(p, text)]
        if matched:
            score += points
            reasons.append(f"{name}: {', '.join(matched)}")

    # Bonus: lambe numbers (phone/CNIC/account jaise)
    if re.search(r"\b\d{11,13}\b", text):
        score += 10
        reasons.append("Long number found (phone/ID/account?)")

    score = min(score, 100)

    if score >= 60:
        verdict = "SCAM"
    elif score >= 30:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"

    return {"score": score, "verdict": verdict, "reasons": reasons}
