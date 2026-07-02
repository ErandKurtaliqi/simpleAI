from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Score:
    name: str
    value: int
    rationale: str


KEYWORDS = {
    "Personalization": ["goal", "learner", "level", "hours", "learning style"],
    "Feasibility": ["weekly", "schedule", "duration", "hours", "realistic"],
    "Practice Quality": ["practice", "task", "checkpoint", "artifact", "review"],
    "Agentic Design": ["agent", "memory", "tool", "workflow", "shared"],
    "Progress Evaluation": ["score", "risk", "milestone", "progress", "failure"],
}


def score_outputs(outputs: list[dict[str, str]]) -> list[Score]:
    text = "\n".join(output["content"].lower() for output in outputs)
    scores: list[Score] = []

    for name, keywords in KEYWORDS.items():
        matches = sum(1 for keyword in keywords if keyword.lower() in text)
        value = min(100, 55 + matches * 10)
        rationale = f"Found {matches}/{len(keywords)} expected signals for {name.lower()}."
        scores.append(Score(name=name, value=value, rationale=rationale))

    return scores


def overall_score(scores: list[Score]) -> int:
    if not scores:
        return 0
    return round(sum(score.value for score in scores) / len(scores))


def score_label(value: int) -> str:
    if value >= 90:
        return "Excellent"
    if value >= 75:
        return "Strong"
    if value >= 60:
        return "Promising"
    return "Needs work"
