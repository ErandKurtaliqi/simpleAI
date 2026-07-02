from __future__ import annotations

from datetime import datetime

from .agents import LearningPlanBrief
from .evaluation import overall_score, score_label, score_outputs
from .tools import (
    assess_learner_profile,
    build_learning_path,
    create_weekly_schedule,
    export_study_plan,
    readiness_check,
    recommend_practice_tasks,
    risk_check,
)


def build_report(brief: LearningPlanBrief, outputs: list[dict[str, str]]) -> str:
    scores = score_outputs(outputs)
    overall = overall_score(scores)
    tool_results = [
        assess_learner_profile(brief),
        build_learning_path(brief),
        create_weekly_schedule(brief),
        recommend_practice_tasks(brief),
        risk_check(brief),
        readiness_check(outputs),
        export_study_plan(brief),
    ]
    score_lines = "\n".join(
        f"- {score.name}: {score.value}/100 - {score.rationale}" for score in scores
    )
    tool_lines = "\n\n".join(f"### {tool.name}\n\n{tool.output}" for tool in tool_results)
    output_sections = "\n\n".join(
        f"## {output['agent']}\n\nProvider: `{output['provider']}`\n\n{output['content']}"
        for output in outputs
    )

    return f"""# StudyFlow AI Learning Plan Report

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}

## Learner Brief

- Learning goal: {brief.learning_goal}
- Learner profile: {brief.learner_profile}
- Current level: {brief.current_level}
- Hours per week: {brief.hours_per_week}
- Duration: {brief.duration_weeks} weeks
- Learning style: {brief.learning_style}
- Known resources: {brief.known_resources}
- Constraints: {brief.constraints}
- Desired outcome: {brief.desired_outcome}
- Risk tolerance: {brief.risk_tolerance}

## Learning Plan Score

Overall: {overall}/100 ({score_label(overall)})

{score_lines}

## Tool Trace

{tool_lines}

{output_sections}
"""
