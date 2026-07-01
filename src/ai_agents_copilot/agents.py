from __future__ import annotations

from dataclasses import dataclass
from textwrap import dedent

from pydantic import BaseModel, Field

from .llm import GeminiClient
from .memory import AgentMemory


class ProjectBrief(BaseModel):
    problem: str = Field(..., min_length=5)
    audience: str = Field(..., min_length=3)
    constraints: str = "Buildable in a short course demo."
    data_sources: str = "User-provided notes and public knowledge."
    desired_outcome: str = "A demo-ready plan with a credible implementation path."
    risk_tolerance: str = "Medium"


@dataclass(frozen=True)
class Agent:
    name: str
    role: str
    instruction: str

    def prompt(self, brief: ProjectBrief, shared_context: str) -> str:
        return dedent(
            f"""
            You are {self.name}, acting as {self.role}.

            Assignment context:
            Build a useful AI-agent project for a Google/Kaggle AI Agents course.
            The answer must be practical, specific, demo-ready, and honest about limitations.

            User project brief:
            Problem: {brief.problem}
            Audience: {brief.audience}
            Constraints: {brief.constraints}
            Data sources: {brief.data_sources}
            Desired outcome: {brief.desired_outcome}
            Risk tolerance: {brief.risk_tolerance}

            Shared memory from previous agents:
            {shared_context or "No previous context yet."}

            Your instruction:
            {self.instruction}

            Return concise markdown with concrete recommendations.
            Include specific assumptions, tradeoffs, and next actions when relevant.
            """
        ).strip()


AGENTS = [
    Agent(
        name="Discovery Agent",
        role="problem framer",
        instruction="Clarify the user pain, success criteria, assumptions, and the smallest demo that proves value.",
    ),
    Agent(
        name="Product Strategy Agent",
        role="product planner",
        instruction="Prioritize the MVP, stretch goals, user journey, and demo narrative.",
    ),
    Agent(
        name="System Architect",
        role="technical planner",
        instruction="Design the agent workflow, state, inputs, outputs, integrations, and reliability strategy.",
    ),
    Agent(
        name="Tool Builder",
        role="tool and function designer",
        instruction="Suggest 4-6 tool-like functions the agent can call, including inputs, outputs, and failure handling.",
    ),
    Agent(
        name="Evaluation Judge",
        role="quality reviewer",
        instruction="Define measurable evaluation checks, failure modes, scorecard criteria, and trust safeguards.",
    ),
    Agent(
        name="Pitch Agent",
        role="demo storyteller",
        instruction="Write a short final pitch and a crisp demo script for a course presentation.",
    ),
]


def _fallback_response(agent: Agent, brief: ProjectBrief, shared_context: str) -> str:
    if agent.name == "Discovery Agent":
        return dedent(
            f"""
            ### Problem Frame
            - Core pain: {brief.problem}
            - Primary users: {brief.audience}
            - Desired outcome: {brief.desired_outcome}
            - Main assumption: users will trust the system more if every recommendation is linked to a clear rationale.
            - Success metric: a user can move from vague idea to scoped demo plan in under 10 minutes.
            - Smallest valuable demo: collect a brief, run specialized agents, produce a scorecard, and export a report.
            - Evidence to show: agent roles, tool calls, shared memory, evaluation, and reproducible output.
            """
        ).strip()

    if agent.name == "Product Strategy Agent":
        return dedent(
            """
            ### Product Plan
            - MVP: brief intake, multi-agent analysis, quality scorecard, and downloadable report.
            - User journey: enter idea -> review agent outputs -> inspect risk score -> export final pitch.
            - Stretch goal: add saved project history and compare multiple solution directions.
            - Demo hook: show the same rough idea becoming a credible plan in one click.
            """
        ).strip()

    if agent.name == "System Architect":
        return dedent(
            """
            ### Architecture
            - Input: structured project brief with problem, audience, constraints, and data sources.
            - Orchestration: sequential specialist agents share context through a compact transcript.
            - State: each agent output becomes shared memory for the next agent and evidence for the scorecard.
            - Output: markdown sections for discovery, product, architecture, tools, evaluation, and pitch.
            - LLM layer: Gemini adapter when `GOOGLE_API_KEY` exists; deterministic fallback otherwise.
            - Reliability: offline mode keeps demos reproducible, while Gemini mode improves creativity and depth.
            - Traceability: each section can be tied back to a role, a tool-like function, or a scorecard signal.
            """
        ).strip()

    if agent.name == "Tool Builder":
        return dedent(
            """
            ### Proposed Tools
            - `clarify_brief(problem, audience)`: extracts assumptions and missing decisions.
            - `scope_mvp(constraints)`: converts constraints into a buildable feature list.
            - `agent_memory_update(agent_output)`: stores useful context for later agents.
            - `risk_check(plan)`: flags vague claims, missing data, and demo failure points.
            - `score_submission(outputs)`: rates relevance, feasibility, specificity, and demo strength.
            - `readiness_check(outputs)`: verifies agents, tools, memory, evaluation, Gemini setup, and reproducibility.
            - `pitch_pack(outputs)`: turns agent outputs into a 60-second presentation script.
            """
        ).strip()

    if agent.name == "Evaluation Judge":
        return dedent(
            """
            ### Evaluation Scorecard
            - Relevance: every recommendation must reference the user brief.
            - Feasibility: each feature should be buildable within the stated constraints.
            - Specificity: avoid generic advice; require named inputs, outputs, risks, and next actions.
            - Agentic quality: the project must show multiple roles, shared state, tool-like functions, and evaluation.
            - Demo reliability: fallback mode must still produce complete output without network access.
            - Readiness: final report should explicitly show how agents, tools, memory, and evaluation are used.

            ### Failure Modes
            - Generic output that could fit any project.
            - No measurable success criteria.
            - Unclear handoff between agents.
            - No explanation of how quality is judged.
            """
        ).strip()

    return dedent(
        f"""
        ### Pitch
        AI Agents Course Copilot helps {brief.audience} transform "{brief.problem}" into a focused product plan.
        The demo shows a team of agents framing the problem, prioritizing an MVP, designing the architecture,
        proposing tools, judging quality, and producing a final pitch. It is practical, explainable,
        and runnable even without an API key.

        ### Demo Script
        1. Enter the project brief.
        2. Run the agent team.
        3. Show how each specialist improves the plan.
        4. Show the quality scorecard and risk notes.
        5. End with the exported report as the submission artifact.
        """
    ).strip()


def run_agent(agent: Agent, brief: ProjectBrief, shared_context: str, llm: GeminiClient | None) -> dict[str, str]:
    if llm and llm.is_configured:
        result = llm.generate(agent.prompt(brief, shared_context))
        return {"agent": agent.name, "provider": result.provider, "content": result.text.strip()}

    return {"agent": agent.name, "provider": "offline-demo", "content": _fallback_response(agent, brief, shared_context)}


def run_workflow(brief: ProjectBrief, llm: GeminiClient | None = None) -> list[dict[str, str]]:
    outputs: list[dict[str, str]] = []
    memory = AgentMemory()

    for agent in AGENTS:
        output = run_agent(agent, brief, memory.context(), llm)
        outputs.append(output)
        memory.add(output["agent"], output["content"])

    return outputs
