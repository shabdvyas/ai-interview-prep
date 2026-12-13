#!/usr/bin/env python3
"""AI Interview Prep - role-based question bank with answer scoring.

Stdlib only. Run plainly for a demo, or interactively:
    python3 ai_interview_prep.py --practice python
"""
import random
import sys

QUESTION_BANK = {
    "python": [
        ("What is the difference between a list and a tuple?",
         ["mutable", "immutable", "list", "tuple"]),
        ("Explain decorators in Python.",
         ["function", "wrapper", "decorator", "@", "modify"]),
        ("How does memory management work in Python?",
         ["garbage", "reference", "counting", "memory"]),
        ("What are generators and why use them?",
         ["yield", "iterator", "memory", "lazy"]),
        ("Difference between == and is?",
         ["value", "identity", "object", "equal"]),
        ("What is a virtual environment?",
         ["isolated", "dependencies", "packages", "environment"]),
    ],
    "data": [
        ("What is the difference between supervised and unsupervised learning?",
         ["labelled", "labeled", "clustering", "classification", "data"]),
        ("How do you handle missing values in a dataset?",
         ["impute", "mean", "median", "drop", "missing"]),
        ("Explain overfitting and how to prevent it.",
         ["overfit", "regularization", "cross-validation", "test", "generalize"]),
        ("What is a JOIN in SQL? Name its types.",
         ["inner", "left", "right", "full", "tables"]),
        ("How do you evaluate a classification model?",
         ["accuracy", "precision", "recall", "f1", "confusion"]),
    ],
    "frontend": [
        ("Explain the difference between let, const and var.",
         ["scope", "block", "reassign", "hoisting"]),
        ("What is the DOM?",
         ["document", "object", "model", "elements", "tree"]),
        ("How does CSS flexbox work?",
         ["flex", "container", "align", "justify", "layout"]),
        ("What is responsive design?",
         ["media", "queries", "screen", "mobile", "breakpoints"]),
        ("Explain event bubbling in JavaScript.",
         ["event", "parent", "propagate", "bubbling", "target"]),
    ],
    "general": [
        ("Tell me about yourself.",
         ["experience", "skills", "project", "goal", "background"]),
        ("What is your biggest strength?",
         ["strength", "example", "skill", "team"]),
        ("Describe a challenge you solved.",
         ["problem", "solution", "result", "learned"]),
        ("Why do you want this role?",
         ["role", "company", "grow", "skills", "interest"]),
        ("Where do you see yourself in 5 years?",
         ["grow", "learn", "lead", "career", "skills"]),
    ],
}

TIPS = [
    "Use the STAR method: Situation, Task, Action, Result.",
    "Give one concrete example for every claim you make.",
    "Keep answers 60-90 seconds; end with what you learned.",
    "Quantify results with numbers wherever possible.",
    "It is fine to pause and think before answering.",
]


def score_answer(answer, keywords):
    """Score 0-100 on keyword coverage, length and structure."""
    if not answer or not answer.strip():
        return {"score": 0, "matched": [], "missing": keywords,
                "feedback": "No answer given."}
    lower = answer.lower()
    matched = [k for k in keywords if k in lower]
    missing = [k for k in keywords if k not in lower]
    keyword_score = len(matched) / len(keywords) * 60 if keywords else 0
    words = len(answer.split())
    if words >= 60:
        length_score = 25
    elif words >= 35:
        length_score = 20
    elif words >= 18:
        length_score = 14
    elif words >= 8:
        length_score = 8
    else:
        length_score = 3
    structure = 15 if any(w in lower for w in
                          ("because", "for example", "first", "result")) else 6
    score = round(keyword_score + length_score + structure)
    if score >= 80:
        feedback = "Excellent - clear, complete and well structured."
    elif score >= 60:
        feedback = "Good - add the missing points and one example."
    elif score >= 40:
        feedback = "Okay start - expand with specifics and examples."
    else:
        feedback = "Too brief - cover the key concepts in more depth."
    return {"score": min(score, 100), "matched": matched,
            "missing": missing, "feedback": feedback}


def get_questions(role, count=3, seed=None):
    role = role.lower()
    if role not in QUESTION_BANK:
        raise ValueError(f"Unknown role '{role}'. Choose: {', '.join(QUESTION_BANK)}")
    rng = random.Random(seed)
    qs = QUESTION_BANK[role][:]
    rng.shuffle(qs)
    return qs[:count]


def demo():
    print("AI Interview Prep - Demo\n" + "=" * 50)
    print("Roles:", ", ".join(QUESTION_BANK))
    for role in QUESTION_BANK:
        print(f"\n[{role.title()}] sample questions:")
        for q, _ in get_questions(role, 2, seed=7):
            print(f"  - {q}")
    print("\n--- Sample answer scoring (Python role) ---")
    q, kw = QUESTION_BANK["python"][0]
    print("Q:", q)
    sample = ("A list is mutable, so I can change its items after creation, "
              "while a tuple is immutable and cannot be changed. For example, "
              "I use a list for a changing shopping cart and a tuple for fixed "
              "coordinates, because tuples are safer and slightly faster.")
    print("A:", sample)
    r = score_answer(sample, kw)
    print(f"\nScore: {r['score']}/100")
    print("Matched keywords:", ", ".join(r["matched"]))
    print("Missing keywords:", ", ".join(r["missing"]) or "none")
    print("Feedback:", r["feedback"])
    print("\nInterview tips:")
    for tip in TIPS:
        print(f"  - {tip}")


def practice(role):
    try:
        questions = get_questions(role, 5)
    except ValueError as e:
        print(e)
        return 1
    total = 0
    for i, (q, kw) in enumerate(questions, 1):
        print(f"\nQ{i}. {q}")
        try:
            answer = input("Your answer: ")
        except EOFError:
            break
        r = score_answer(answer, kw)
        total += r["score"]
        print(f"Score {r['score']}/100 - {r['feedback']}")
        if r["missing"]:
            print("Try to mention:", ", ".join(r["missing"]))
    print(f"\nAverage score: {total // max(len(questions), 1)}/100")
    return 0


def main(argv):
    if len(argv) >= 3 and argv[1] == "--practice":
        return practice(argv[2])
    demo()
    print("\nTip: run with --practice python for interactive practice.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
