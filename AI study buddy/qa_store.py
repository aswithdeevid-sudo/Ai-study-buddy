"""
qa_store.py - Handles saving and loading Q&A pairs and study progress to/from JSON files.
"""

import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QA_FILE = os.path.join(BASE_DIR, "qa_history.json")
PROGRESS_FILE = os.path.join(BASE_DIR, "progress_history.json")

DEFAULT_SAMPLES = [
    {
        "topic": "Java",
        "question": "What is OOP in Java?",
        "answer": (
            "Object-Oriented Programming (OOP) in Java organizes code into reusable blueprints called classes "
            "and real instances called objects, just like a blueprint for a house and the actual houses built from it. "
            "Its four main pillars are Encapsulation, Inheritance, Polymorphism, and Abstraction, which keep large programs "
            "clean, modular, and easy to maintain! ☕"
        ),
    },
    {
        "topic": "Python",
        "question": "Explain Arrays in Python",
        "answer": (
            "In Python, you usually store ordered collections of items using lists (or the array module and NumPy arrays for numbers), "
            "similar to a numbered row of lockers where each locker holds one value. You can quickly look up any item by its index starting at 0, "
            "loop through all items, or add and remove elements dynamically! 🐍"
        ),
    },
    {
        "topic": "Databases",
        "question": "What is a Database?",
        "answer": (
            "A database is an organized digital collection of data stored so computers can search, update, and retrieve information in milliseconds. "
            "Think of it like a super-smart library catalog where every book, shelf, and borrower is cross-referenced neatly in tables or documents! 🗄️"
        ),
    },
    {
        "topic": "AI & ML",
        "question": "Difference between AI and ML?",
        "answer": (
            "Artificial Intelligence (AI) is the broad goal of making machines perform tasks that normally require human intelligence, "
            "while Machine Learning (ML) is a specific subset of AI where computers learn patterns from data instead of following fixed rules. "
            "Think of AI as the whole sport of cooking, and ML as learning recipes automatically by tasting thousands of dishes! 🤖"
        ),
    },
]


def detect_topic(question: str) -> str:
    """Infer a friendly subject tag from the question text."""
    q = question.lower()
    topic_rules = [
        ("Python", ["python", "pip", "pandas", "numpy", "django", "flask", "streamlit", "list comprehension"]),
        ("Java", ["java", "jvm", "oop", "spring", "class", "inheritance", "polymorphism"]),
        ("Databases", ["database", "sql", "mysql", "postgres", "mongodb", "nosql", "table", "query", "join"]),
        ("AI & ML", ["ai", "ml", "machine learning", "artificial intelligence", "neural", "deep learning", "llm", "model"]),
        ("Web Dev", ["html", "css", "javascript", "react", "api", "http", "dom", "frontend", "backend"]),
        ("Data Structures", ["array", "linked list", "stack", "queue", "tree", "graph", "hash", "algorithm", "sort"]),
        ("Math", ["calculus", "algebra", "matrix", "probability", "statistics", "equation", "derivative"]),
        ("Science", ["physics", "chemistry", "biology", "atom", "cell", "gravity", "photosynthesis", "dna"]),
    ]
    for topic, keywords in topic_rules:
        if any(kw in q for kw in keywords):
            return topic
    return "General"


def load_qa() -> list[dict]:
    """Load all saved Q&A pairs from JSON file."""
    if not os.path.exists(QA_FILE):
        return []
    try:
        with open(QA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []


def _write_qa(entries: list[dict]) -> None:
    with open(QA_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)


def save_qa(topic: str, question: str, answer: str) -> dict:
    """Append a new Q&A entry to the JSON file and return the saved entry."""
    entries = load_qa()
    clean_q = question.strip()
    clean_a = answer.strip()
    clean_t = topic.strip() or detect_topic(clean_q)

    # Avoid exact duplicate question+answer consecutive saves
    for existing in entries:
        if existing.get("question", "").strip().lower() == clean_q.lower() and existing.get("answer", "").strip() == clean_a:
            return existing

    next_id = max((e.get("id", 0) for e in entries), default=0) + 1
    entry = {
        "id": next_id,
        "topic": clean_t,
        "question": clean_q,
        "answer": clean_a,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    entries.append(entry)
    _write_qa(entries)
    return entry


def delete_qa(entry_id: int) -> bool:
    """Delete a Q&A entry by its ID. Returns True if found and deleted."""
    entries = load_qa()
    new_entries = [e for e in entries if e.get("id") != entry_id]
    if len(new_entries) == len(entries):
        return False
    for i, entry in enumerate(new_entries, start=1):
        entry["id"] = i
    _write_qa(new_entries)
    return True


def clear_all_qa() -> None:
    """Delete all saved Q&A entries."""
    _write_qa([])


def seed_default_qa_if_missing() -> None:
    """Seed initial study topics only on first run when qa_history.json does not exist."""
    if os.path.exists(QA_FILE):
        return
    load_sample_qa()


def load_sample_qa() -> int:
    """Add default sample study questions if not already present. Returns count added."""
    entries = load_qa()
    existing_qs = {e.get("question", "").strip().lower() for e in entries}
    added = 0
    for sample in DEFAULT_SAMPLES:
        if sample["question"].lower() not in existing_qs:
            save_qa(sample["topic"], sample["question"], sample["answer"])
            added += 1
    return added


def load_progress() -> dict:
    """Load persisted quiz/XP progress stats."""
    default = {"quiz_attempts": 0, "quiz_correct": 0, "recent_quiz": []}
    if not os.path.exists(PROGRESS_FILE):
        return default
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return default
            return {
                "quiz_attempts": int(data.get("quiz_attempts", 0)),
                "quiz_correct": int(data.get("quiz_correct", 0)),
                "recent_quiz": list(data.get("recent_quiz", [])),
            }
    except (json.JSONDecodeError, IOError, ValueError):
        return default


def record_quiz_attempt(question: str, correct: bool, score: float, user_answer: str = "", correct_answer: str = "") -> dict:
    """Persist a single answered quiz question so progress survives reloads."""
    prog = load_progress()
    prog["quiz_attempts"] += 1
    if correct:
        prog["quiz_correct"] += 1
    prog["recent_quiz"].append({
        "question": question,
        "correct": correct,
        "score": score,
        "user_answer": user_answer,
        "correct_answer": correct_answer,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    prog["recent_quiz"] = prog["recent_quiz"][-30:]
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=2, ensure_ascii=False)
    return prog


def clear_progress() -> None:
    """Reset persisted quiz progress."""
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump({"quiz_attempts": 0, "quiz_correct": 0, "recent_quiz": []}, f, indent=2)
