# pii.py

from presidio_analyzer import AnalyzerEngine, PatternRecognizer, Pattern
from config import PII_CONTEXT_WORDS

analyzer = AnalyzerEngine()

# -------------------------
# Custom Recognizer Example
# Detect API Keys
# -------------------------

api_key_pattern = Pattern(
    name="api_key_pattern",
    regex=r"sk-[A-Za-z0-9]{20,}",
    score=0.8,
)

api_key_recognizer = PatternRecognizer(
    supported_entity="API_KEY",
    patterns=[api_key_pattern],
    context=PII_CONTEXT_WORDS
)

analyzer.registry.add_recognizer(api_key_recognizer)


def detect_pii(text: str):
    """
    Detect PII entities using Presidio
    """

    results = analyzer.analyze(
        text=text,
        language="en"
    )

    entities = []

    for r in results:
        entities.append({
            "entity": r.entity_type,
            "start": r.start,
            "end": r.end,
            "score": r.score
        })

    return entities