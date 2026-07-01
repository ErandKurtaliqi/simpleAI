from __future__ import annotations

from datetime import datetime

from .agents import ProjectBrief
from .evaluation import overall_score, score_label, score_outputs
from .tools import clarify_brief, pitch_pack, readiness_check, risk_check, scope_mvp


def build_report(brief: ProjectBrief, outputs: list[dict[str, str]]) -> str:
    scores = score_outputs(outputs)
    overall = overall_score(scores)
    tool_results = [
        clarify_brief(brief),
        scope_mvp(brief),
        risk_check(brief),
        readiness_check(outputs),
        pitch_pack(brief),
    ]
    score_lines = "\n".join(
        f"- {score.name}: {score.value}/100 - {score.rationale}" for score in scores
    )
    tool_lines = "\n\n".join(f"### {tool.name}\n\n{tool.output}" for tool in tool_results)
    output_sections = "\n\n".join(
        f"## {output['agent']}\n\nProvider: `{output['provider']}`\n\n{output['content']}"
        for output in outputs
    )

    return f"""# AI Agents Course Copilot Report

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}

## Brief

- Problem: {brief.problem}
- Audience: {brief.audience}
- Constraints: {brief.constraints}
- Data sources: {brief.data_sources}
- Desired outcome: {brief.desired_outcome}
- Risk tolerance: {brief.risk_tolerance}

## Submission Score

Overall: {overall}/100 ({score_label(overall)})

{score_lines}

## Tool Trace

{tool_lines}

{output_sections}
"""
