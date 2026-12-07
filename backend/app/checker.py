import math
import re
from zxcvbn import zxcvbn

STRENGTH_LABELS = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"]


def charset_size(password: str) -> int:
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"\d", password):
        size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        size += 32
    return size


def entropy_bits(password: str) -> float:
    pool = charset_size(password)
    if pool == 0 or not password:
        return 0.0
    return round(len(password) * math.log2(pool), 2)


def analyze(password: str) -> dict:
    if not password:
        return {
            "length": 0,
            "score": 0,
            "entropy": 0.0,
            "strength_label": STRENGTH_LABELS[0],
            "feedback": ["Password is empty."],
            "suggestions": ["Enter a password."],
            "crack_time_display": "instant",
        }

    result = zxcvbn(password)
    score = result["score"]
    feedback = []
    suggestions = list(result["feedback"].get("suggestions", []))
    warning = result["feedback"].get("warning", "")
    if warning:
        feedback.append(warning)

    if len(password) < 8:
        feedback.append("Too short — use at least 12 characters.")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters.")
    if not re.search(r"\d", password):
        suggestions.append("Add digits.")
    if not re.search(r"[^A-Za-z0-9]", password):
        suggestions.append("Add symbols.")

    return {
        "length": len(password),
        "score": score,
        "entropy": entropy_bits(password),
        "strength_label": STRENGTH_LABELS[score],
        "feedback": feedback,
        "suggestions": suggestions,
        "crack_time_display": str(
            result["crack_times_display"]["offline_slow_hashing_1e4_per_second"]
        ),
    }
