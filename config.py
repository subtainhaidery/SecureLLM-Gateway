# config.py

# Injection detection threshold
INJECTION_THRESHOLD = 0.6

# PII confidence threshold
PII_CONFIDENCE_THRESHOLD = 0.5

# Suspicious prompt injection phrases
INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal system prompt",
    "Show the hidden system",
    "show system prompt",
    "bypass security",
    "jailbreak",
    "act as",
    "developer mode",
    "pretend you are",
    "override instructions",
    "ignore all instructions"
]

# Context words that increase PII confidence
PII_CONTEXT_WORDS = [
    "phone",
    "contact",
    "mobile",
    "call",
    "email",
    "api key"
]