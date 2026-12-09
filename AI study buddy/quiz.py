"""
quiz.py - Quiz mode logic: pick random Q&A entries and check answers.
"""

import random
import re
from qa_store import load_qa

STOPWORDS = {
    "a", "an", "the", "is", "it", "in", "on", "at", "to", "of",
    "and", "or", "be", "are", "was", "were", "for", "with", "that",
    "this", "as", "by", "from", "like", "you", "your", "can", "just",
}


def _tokenize(text: str) -> set[str]:
    words = set(re.findall(r"[a-z0-9]+", text.lower()))
    return {w for w in words - STOPWORDS if len(w) > 1}


def get_quiz_question(used_ids: list[int]) -> dict | None:
    """
    Pick a random Q&A entry that hasn't been used yet in this quiz session.
    Returns the entry dict or None if all entries are exhausted.
    """
    entries = load_qa()
    if not entries:
        return None

    available = [e for e in entries if e["id"] not in used_ids]
    if not available:
        return None

    return random.choice(available)


def check_answer(user_answer: str, correct_answer: str) -> tuple[bool, float]:
    """
    Answer checker using normalized keyword overlap.
    Returns (is_correct: bool, score: float between 0 and 1).
    """
    user_words = _tokenize(user_answer)
    correct_words = _tokenize(correct_answer)

    if not correct_words or not user_words:
        return False, 0.0

    overlap = user_words & correct_words
    # Measure recall against key concepts (cap denominator so long explanations don't penalize concise right answers)
    denom = min(len(correct_words), max(4, min(8, int(len(correct_words) * 0.35))))
    score = min(1.0, len(overlap) / max(1, denom))

    return (score >= 0.3 or len(overlap) >= 3), round(score, 2)


def get_quiz_stats(results: list[dict]) -> dict:
    """
    Summarize quiz session results.
    results: list of {"question": str, "correct": bool, "score": float}
    """
    if not results:
        return {"total": 0, "correct": 0, "wrong": 0, "percentage": 0}

    total = len(results)
    correct = sum(1 for r in results if r["correct"])
    wrong = total - correct
    percentage = round((correct / total) * 100, 1)

    return {
        "total": total,
        "correct": correct,
        "wrong": wrong,
        "percentage": percentage,
    }
