from __future__ import annotations

from dataclasses import dataclass
from textwrap import dedent

from pydantic import BaseModel, Field

from .llm import GeminiClient
from .memory import AgentMemory


class LearningPlanBrief(BaseModel):
    learning_goal: str = Field(..., min_length=5)
    learner_profile: str = Field(..., min_length=3)
    current_level: str = "Beginner"
    hours_per_week: int = Field(default=5, ge=1, le=80)
    duration_weeks: int = Field(default=4, ge=1, le=52)
    learning_style: str = "Balanced: short lessons, practice tasks, and weekly review."
    known_resources: str = "No fixed resources yet."
    constraints: str = "Plan must be realistic, measurable, and easy to follow."
    desired_outcome: str = "A personalized learning plan with weekly milestones and practice tasks."
    risk_tolerance: str = "Medium"


@dataclass(frozen=True)
class Agent:
    name: str
    role: str
    instruction: str

    def prompt(self, brief: LearningPlanBrief, shared_context: str) -> str:
        return dedent(
            f"""
            You are {self.name}, acting as {self.role}.

            Assignment context:
            Build StudyFlow AI: a multi-agent system for personalized learning plans.
            The answer must be practical, specific, learner-centered, measurable, and honest about limitations.

            Learner brief:
            Learning goal: {brief.learning_goal}
            Learner profile: {brief.learner_profile}
            Current level: {brief.current_level}
            Hours per week: {brief.hours_per_week}
            Duration: {brief.duration_weeks} weeks
            Learning style: {brief.learning_style}
            Known resources: {brief.known_resources}
            Constraints: {brief.constraints}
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
        name="Learner Profile Agent",
        role="learner needs analyst",
        instruction="Clarify the learner goal, current level, constraints, motivation, assumptions, and success criteria.",
    ),
    Agent(
        name="Curriculum Planner Agent",
        role="learning path designer",
        instruction="Break the goal into sequenced modules, milestones, prerequisites, and outcomes.",
    ),
    Agent(
        name="Schedule Builder Agent",
        role="weekly plan designer",
        instruction="Create a realistic weekly schedule using the learner's available time and duration.",
    ),
    Agent(
        name="Practice Coach Agent",
        role="practice and accountability coach",
        instruction="Recommend practice tasks, checkpoints, review habits, and ways to stay consistent.",
    ),
    Agent(
        name="Progress Evaluation Agent",
        role="learning plan evaluator",
        instruction="Define measurable progress checks, failure modes, plan quality criteria, and adaptation rules.",
    ),
    Agent(
        name="Study Plan Presenter Agent",
        role="final plan storyteller",
        instruction="Summarize the personalized plan clearly and write a crisp presentation script.",
    ),
]


def _fallback_response(agent: Agent, brief: LearningPlanBrief, shared_context: str) -> str:
    if agent.name == "Learner Profile Agent":
        return dedent(
            f"""
            ### Learner Profile
            - Learning goal: {brief.learning_goal}
            - Learner profile: {brief.learner_profile}
            - Current level: {brief.current_level}
            - Time budget: {brief.hours_per_week} hours per week for {brief.duration_weeks} weeks.
            - Learning style: {brief.learning_style}
            - Desired outcome: {brief.desired_outcome}
            - Success metric: the learner can explain the topic, complete practice tasks, and track weekly progress.
            - Main assumption: the plan is more useful when milestones are small, measurable, and adapted to available time.
            """
        ).strip()

    if agent.name == "Curriculum Planner Agent":
        return dedent(
            f"""
            ### Learning Path
            - Week 1: build foundations for "{brief.learning_goal}" and collect baseline notes.
            - Week 2: study core concepts and complete guided practice.
            - Week 3: apply the concepts in a small learner-owned project or exercise set.
            - Week 4+: review weak areas, increase difficulty, and prepare a final summary.
            - Milestone design: every week ends with one visible artifact, quiz, or reflection.
            """
        ).strip()

    if agent.name == "Schedule Builder Agent":
        return dedent(
            f"""
            ### Weekly Schedule
            - Total study budget: {brief.hours_per_week * brief.duration_weeks} hours.
            - Weekly pattern: 40% learning, 40% practice, 20% review and reflection.
            - Suggested cadence: 3 focused sessions per week, plus one short checkpoint.
            - Adaptation rule: if practice tasks take too long, reduce new content before reducing review.
            - Shared memory: each agent output becomes context for the next agent and evidence for the final report.
            - Gemini readiness: the same workflow can use Gemini when an API key is configured, or offline mode for reproducible demos.
            """
        ).strip()

    if agent.name == "Practice Coach Agent":
        return dedent(
            """
            ### Practice Plan
            - Start each week with one concept map or short summary.
            - Complete two practice tasks before moving to advanced material.
            - Keep a mistake log with cause, fix, and retry date.
            - End each week with a self-check: explain, apply, and reflect.
            - Use small deliverables to make progress visible instead of relying only on reading time.
            - Tool-supported actions: `assess_learner_profile`, `build_learning_path`, `create_weekly_schedule`, `recommend_practice_tasks`, and `risk_check`.
            """
        ).strip()

    if agent.name == "Progress Evaluation Agent":
        return dedent(
            """
            ### Progress Evaluation
            - Personalization: plan must use goal, level, time budget, duration, and learning style.
            - Feasibility: weekly workload must fit the available hours.
            - Measurability: every milestone needs an artifact, quiz, practice task, or reflection.
            - Adaptability: weak areas should trigger review before new content.
            - Reliability: offline mode must still produce a complete learning plan without network access.

            ### Failure Modes
            - A plan that is too broad for the duration.
            - Too much passive reading and not enough practice.
            - No weekly proof of progress.
            - No adaptation when the learner falls behind.
            """
        ).strip()

    return dedent(
        f"""
        ### Final StudyFlow Plan Summary
        StudyFlow AI helps {brief.learner_profile} build a personalized plan for "{brief.learning_goal}".
        The system uses specialized agents to understand the learner, design the curriculum, build a weekly schedule,
        recommend practice tasks, evaluate progress, and export a final learning plan.

        ### Demo Script
        1. Enter the learning goal, level, time budget, duration, and learning style.
        2. Run the agent team.
        3. Show the personalized learning path and weekly schedule.
        4. Show the practice plan, scorecard, and risk notes.
        5. End with the exported study plan report.
        """
    ).strip()


def run_agent(agent: Agent, brief: LearningPlanBrief, shared_context: str, llm: GeminiClient | None) -> dict[str, str]:
    if llm and llm.is_configured:
        result = llm.generate(agent.prompt(brief, shared_context))
        return {"agent": agent.name, "provider": result.provider, "content": result.text.strip()}

    return {"agent": agent.name, "provider": "offline-demo", "content": _fallback_response(agent, brief, shared_context)}


def run_workflow(brief: LearningPlanBrief, llm: GeminiClient | None = None) -> list[dict[str, str]]:
    outputs: list[dict[str, str]] = []
    memory = AgentMemory()

    for agent in AGENTS:
        output = run_agent(agent, brief, memory.context(), llm)
        outputs.append(output)
        memory.add(output["agent"], output["content"])

    return outputs
