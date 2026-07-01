from __future__ import annotations

from dataclasses import dataclass

from .agents import ProjectBrief


@dataclass(frozen=True)
class ToolResult:
    name: str
    output: str


def clarify_brief(brief: ProjectBrief) -> ToolResult:
    output = (
        f"Audience: {brief.audience}. Core problem: {brief.problem}. "
        "Missing decisions to validate: data availability, evaluation metric, and final demo format."
    )
    return ToolResult("clarify_brief", output)


def scope_mvp(brief: ProjectBrief) -> ToolResult:
    output = (
        "MVP features: structured brief intake, multi-agent reasoning, shared memory, "
        "readiness scorecard, risk notes, and downloadable report."
    )
    return ToolResult("scope_mvp", output)


def risk_check(brief: ProjectBrief) -> ToolResult:
    risks = [
        "Output may be too generic if the user brief is vague.",
        "External model calls may fail without a configured API key.",
        "A strong submission needs evidence of agents, tools, memory, and evaluation.",
    ]
    if brief.risk_tolerance.lower() == "low":
        risks.append("Keep the demo path offline-first to reduce presentation risk.")
    return ToolResult("risk_check", "\n".join(f"- {risk}" for risk in risks))


def readiness_check(outputs: list[dict[str, str]]) -> ToolResult:
    text = "\n".join(output["content"].lower() for output in outputs)
    criteria = {
        "Agent roles": ["discovery", "strategist", "architect", "tool", "judge", "pitch"],
        "Tool use": ["clarify_brief", "scope_mvp", "risk_check", "score_submission"],
        "Memory": ["memory", "shared context", "state"],
        "Evaluation": ["scorecard", "failure", "reliability", "quality"],
        "Gemini readiness": ["gemini", "api key", "model"],
        "Reproducibility": ["offline", "deterministic", "report"],
    }
    lines = []
    for label, signals in criteria.items():
        hits = sum(signal in text for signal in signals)
        status = "PASS" if hits >= max(1, len(signals) // 2) else "REVIEW"
        lines.append(f"- {label}: {status} ({hits}/{len(signals)} signals)")
    return ToolResult("readiness_check", "\n".join(lines))


def pitch_pack(brief: ProjectBrief) -> ToolResult:
    output = (
        f"AI Agents Course Copilot helps {brief.audience} turn '{brief.problem}' "
        "into a scoped, evaluated, and presentation-ready AI agent project."
    )
    return ToolResult("pitch_pack", output)

