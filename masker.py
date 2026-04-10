# masker.py

import re

def mask_text(text, entities):
    """
    Mask detected PII using asterisks (*)
    """

    if not entities:
        return text

    masked_text = text

    # sort entities in reverse order so indexes stay correct
    entities = sorted(entities, key=lambda x: x["start"], reverse=True)

    for entity in entities:

        start = entity["start"]
        end = entity["end"]

        original_value = masked_text[start:end]

        # Replace numbers with *
        masked_value = re.sub(r"\d", "*", original_value)

        # If no numbers exist, mask entire entity
        if masked_value == original_value:
            masked_value = "*" * len(original_value)

        masked_text = (
            masked_text[:start]
            + masked_value
            + masked_text[end:]
        )

    return masked_text