# decision.py

from config import INJECTION_THRESHOLD

def make_decision(injection_score, pii_entities):
    """
    Decide system action
    """

    # Block if injection attack detected
    if injection_score >= INJECTION_THRESHOLD:
        return "BLOCK"

    # Mask if PII detected
    if len(pii_entities) > 0:
        return "MASK"

    # Otherwise allow
    return "ALLOW"