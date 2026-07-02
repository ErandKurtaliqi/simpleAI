from __future__ import annotations

from dataclasses import dataclass

from .agents import LearningPlanBrief


@dataclass(frozen=True)
class ToolResult:
    name: str
    output: str


def assess_learner_profile(brief: LearningPlanBrief) -> ToolResult:
    output = (
        f"Learner: {brief.learner_profile}. Goal: {brief.learning_goal}. "
        f"Level: {brief.current_level}. Time: {brief.hours_per_week} hours/week for {brief.duration_weeks} weeks. "
        "Validate motivation, prior knowledge, and preferred proof of progress."
    )
    return ToolResult("assess_learner_profile", output)


def build_learning_path(brief: LearningPlanBrief) -> ToolResult:
    output = (
        "Learning path: foundations, guided practice, applied mini-project, review, and final reflection. "
        "Each stage should produce a visible artifact or measurable checkpoint."
    )
    return ToolResult("build_learning_path", output)


def create_weekly_schedule(brief: LearningPlanBrief) -> ToolResult:
    total_hours = brief.hours_per_week * brief.duration_weeks
    output = (
        f"Allocate {total_hours} total hours across {brief.duration_weeks} weeks: "
        "40% learning, 40% practice, and 20% review. Keep at least one checkpoint each week."
    )
    return ToolResult("create_weekly_schedule", output)


def recommend_practice_tasks(brief: LearningPlanBrief) -> ToolResult:
    output = (
        "Recommended tasks: concept summary, flashcard or quiz check, two applied exercises, "
        "mistake log, and one weekly explanation in the learner's own words."
    )
    return ToolResult("recommend_practice_tasks", output)


def risk_check(brief: LearningPlanBrief) -> ToolResult:
    risks = [
        "The plan may be too broad if the learning goal is vague.",
        "The weekly workload may be unrealistic if available hours are low.",
        "Progress may be hard to measure without practice artifacts or checkpoints.",
    ]
    if brief.risk_tolerance.lower() == "low":
        risks.append("Prefer fewer resources and more review checkpoints to reduce overload.")
    return ToolResult("risk_check", "\n".join(f"- {risk}" for risk in risks))


def readiness_check(outputs: list[dict[str, str]]) -> ToolResult:
    text = "\n".join(output["content"].lower() for output in outputs)
    criteria = {
        "Learning agents": ["learner", "curriculum", "schedule", "practice", "evaluation", "presenter"],
        "Learning tools": ["assess_learner_profile", "build_learning_path", "create_weekly_schedule", "risk_check"],
        "Personalization": ["goal", "level", "hours", "duration", "learning style"],
        "Progress evaluation": ["milestone", "checkpoint", "practice", "review", "progress"],
        "Gemini readiness": ["gemini", "api key", "model"],
        "Reproducibility": ["offline", "deterministic", "report"],
    }
    lines = []
    for label, signals in criteria.items():
        hits = sum(signal in text for signal in signals)
        status = "PASS" if hits >= max(1, len(signals) // 2) else "REVIEW"
        lines.append(f"- {label}: {status} ({hits}/{len(signals)} signals)")
    return ToolResult("readiness_check", "\n".join(lines))


def export_study_plan(brief: LearningPlanBrief) -> ToolResult:
    output = (
        f"StudyFlow AI helps {brief.learner_profile} learn '{brief.learning_goal}' through "
        "a personalized, measurable, and exportable study plan."
    )
    return ToolResult("export_study_plan", output)
