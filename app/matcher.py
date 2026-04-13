"""Text normalization and response matching logic."""

from __future__ import annotations

import re
import unicodedata

STOPWORDS = {
    "a",
    "al",
    "como",
    "con",
    "cual",
    "cuál",
    "cuando",
    "de",
    "del",
    "el",
    "en",
    "es",
    "esta",
    "este",
    "la",
    "las",
    "lo",
    "los",
    "me",
    "mi",
    "para",
    "por",
    "que",
    "qué",
    "se",
    "si",
    "sin",
    "sobre",
    "su",
    "te",
    "tu",
    "un",
    "una",
    "uno",
    "y",
}


def normalize_text(text: str) -> str:
    """Normalize text for robust matching against known patterns."""
    text = text.strip().lower()
    no_accents = "".join(
        ch
        for ch in unicodedata.normalize("NFD", text)
        if unicodedata.category(ch) != "Mn"
    )
    clean_text = re.sub(r"[^a-z0-9\s]", " ", no_accents)
    return " ".join(clean_text.split())


def tokenize_text(text: str) -> list[str]:
    """Split text into relevant tokens, removing filler words."""
    return [
        token
        for token in normalize_text(text).split()
        if token and token not in STOPWORDS
    ]


def _token_match_score(user_tokens: list[str], pattern_tokens: list[str]) -> float:
    """Calculate similarity score between meaningful user and pattern tokens."""
    if not user_tokens or not pattern_tokens:
        return 0.0

    user_set = set(user_tokens)
    pattern_set = set(pattern_tokens)
    shared_tokens = user_set & pattern_set
    if not shared_tokens:
        return 0.0

    pattern_coverage = len(shared_tokens) / len(pattern_set)
    user_coverage = len(shared_tokens) / len(user_set)
    full_pattern_bonus = 0.2 if pattern_set.issubset(user_set) else 0.0
    return (pattern_coverage * 0.7) + (user_coverage * 0.3) + full_pattern_bonus


def get_best_answer(user_input: str, knowledge_base: dict) -> str | None:
    """Return best answer using direct and token-based matching."""
    normalized_input = normalize_text(user_input)
    input_tokens = tokenize_text(user_input)
    best_answer = None
    best_score = 0.0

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

                pattern_tokens = tokenize_text(pattern)
                score = _token_match_score(input_tokens, pattern_tokens)
                if score > best_score:
                    best_score = score
                    best_answer = item["answer"]

    if best_score >= 0.65:
        return best_answer
    return None
