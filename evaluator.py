"""
🤖 AI Evaluator
A simple Python tool that scores responses using clarity, relevance, and structure.
Useful for AI evaluation, rubric grading, and micro‑task workflows.

Part of the Catatonix AI Evaluation Toolkit.
Author: Thomas Moore (Catatonix)
"""

import sys
import json

def score_clarity(text):
    words = len(text.split())
    return 2 if words < 5 else 4 if words < 20 else 5

def score_relevance(text):
    keywords = ["because", "therefore", "so", "in conclusion"]
    hits = sum(1 for k in keywords if k in text.lower())
    return min(5, 2 + hits)

def score_structure(text):
    sentences = [s for s in text.split(".") if s.strip()]
    return 5 if len(sentences) >= 2 else 3 if len(sentences) == 1 else 1

def evaluate(text):
    clarity = score_clarity(text)
    relevance = score_relevance(text)
    structure = score_structure(text)
    overall = round((clarity + relevance + structure) / 3, 2)
    return {
        "input_text": text,
        "scores": {
            "clarity": clarity,
            "relevance": relevance,
            "structure": structure,
            "overall": overall,
        },
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: python evaluator.py \"Your response here\"")
        sys.exit(1)
    print(json.dumps(evaluate(sys.argv[1]), indent=2))

if __name__ == "__main__":
    main()
