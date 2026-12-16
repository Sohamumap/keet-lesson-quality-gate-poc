"""Quality gate for AI-generated lessons: checks a generated course before a learner sees it."""
import re

STOP = set("the a an of to in is are and or for on with by as be it that this what which how why does do".split())


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 2}


def check_question(q, script):
    """Return a list of problems with one multiple-choice question."""
    problems = []
    opts = q["options"]
    if q["answer"] not in opts:
        problems.append("answer key is not one of the options")
    if len(set(o.strip().lower() for o in opts)) < len(opts):
        problems.append("duplicate options")
    if len(opts) < 3:
        problems.append("fewer than 3 options")
    if q["answer"] in opts:
        key = words(q["answer"])
        if key and not key & words(script):
            problems.append("answer is not supported by the explainer script")
        lens = [len(o) for o in opts]
        if len(q["answer"]) > 1.8 * (sum(lens) - len(q["answer"])) / max(1, len(opts) - 1):
            problems.append("answer is much longer than the distractors (giveaway)")
    if any(o.lower() in ("all of the above", "none of the above") for o in opts):
        problems.append("uses all/none of the above")
    return problems


def check_course(course):
    report = {"lessons": [], "ordering": []}
    seen_concepts = set()
    prev_level = 0
    for i, lesson in enumerate(course["lessons"]):
        issues = []
        for c in lesson.get("requires", []):
            if c not in seen_concepts:
                issues.append(f"uses concept '{c}' before any lesson teaches it")
        if lesson["level"] < prev_level - 1:
            issues.append(f"difficulty drops from {prev_level} to {lesson['level']}")
        prev_level = max(prev_level, lesson["level"])
        seen_concepts.update(lesson.get("teaches", []))
        for j, q in enumerate(lesson["quiz"]):
            for p in check_question(q, lesson["script"]):
                issues.append(f"Q{j + 1}: {p}")
        report["lessons"].append({"title": lesson["title"], "issues": issues})
    report["pass"] = all(not l["issues"] for l in report["lessons"])
    return report
