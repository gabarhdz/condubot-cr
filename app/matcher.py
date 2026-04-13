"""Text normalization and response matching logic."""

from __future__ import annotations

import unicodedata


def normalize_text(text: str) -> str:
    """Normalize text for robust matching against known patterns."""
    text = text.strip().lower()
    no_accents = "".join(
        ch
        for ch in unicodedata.normalize("NFD", text)
        if unicodedata.category(ch) != "Mn"
    )
    return " ".join(no_accents.split())


def get_best_answer(user_input: str, knowledge_base: dict) -> str | None:
    """Return best answer using exact/contains matching against known patterns."""
    normalized_input = normalize_text(user_input)

    for intents in knowledge_base.values():
        for item in intents:
            for pattern in item["patterns"]:
                normalized_pattern = normalize_text(pattern)
                if (
                    normalized_input == normalized_pattern
                    or normalized_pattern in normalized_input
                    or normalized_input in normalized_pattern
                ):
                    return item["answer"]
    return None
