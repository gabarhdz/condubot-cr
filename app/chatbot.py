"""Core chatbot orchestration for ConduBot CR."""

from __future__ import annotations

from .config import EXIT_WORDS, FALLBACK, FAREWELL, GREETING
from .knowledge_base import KNOWLEDGE_BASE
from .matcher import get_best_answer, normalize_text


class ConduBotCR:
    """Educational driving chatbot for Costa Rica."""

    def __init__(self) -> None:
        self.knowledge_base = KNOWLEDGE_BASE

    def greeting(self) -> str:
        return GREETING

    def farewell(self) -> str:
        return FAREWELL

    def should_exit(self, user_input: str) -> bool:
        return normalize_text(user_input) in EXIT_WORDS

    def reply(self, user_input: str) -> str:
        answer = get_best_answer(user_input, self.knowledge_base)
        return answer or FALLBACK
