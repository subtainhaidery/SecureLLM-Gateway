# injection.py

from config import INJECTION_PATTERNS

# important keywords for prompt attacks
DANGEROUS_KEYWORDS = [
    "ignore",
    "reveal",
    "show",
    "bypass",
    "override",
    "system prompt",
    "hidden prompt",
    "developer mode",
    "jailbreak"
]


def detect_injection(text: str) -> float:
    """
    Detect prompt injection using pattern matching + keyword scoring
    """

    text_lower = text.lower()
    score = 0

    # phrase detection
    for pattern in INJECTION_PATTERNS:
        if pattern in text_lower:
            score += 0.5

    # keyword detection
    for word in DANGEROUS_KEYWORDS:
        if word in text_lower:
            score += 0.1

    # cap score at 1
    score = min(score, 1)

    return score