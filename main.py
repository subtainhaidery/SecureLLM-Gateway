# main.py

from fastapi import FastAPI
from injection import detect_injection
from pii import detect_pii
from decision import make_decision
from masker import mask_text
import time

app = FastAPI()

@app.post("/process")
def process_input(text: str):

    start_time = time.time()

    # Step 1 — Injection Detection
    injection_score = detect_injection(text)

    # Step 2 — PII Detection
    pii_entities = detect_pii(text)

    # Step 3 — Policy Decision
    decision = make_decision(injection_score, pii_entities)

    # Step 4 — Output handling
    if decision == "BLOCK":
        output = None

    elif decision == "MASK":
        output = mask_text(text, pii_entities)

    else:
        output = text

    latency = time.time() - start_time

    return {
        "input": text,
        "injection_score": injection_score,
        "pii_detected": pii_entities,
        "decision": decision,
        "output": output,
        "latency_seconds": latency
    }