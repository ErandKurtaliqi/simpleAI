# AI Agents Course Copilot Report

Generated: 2026-07-01 09:23

## Brief

- Problem: Students lose time turning rough AI ideas into focused demo-ready plans
- Audience: Kaggle beginners
- Constraints: Buildable in a short course demo.
- Data sources: User-provided notes and public knowledge.
- Desired outcome: A demo-ready plan with a credible implementation path.
- Risk tolerance: Medium

## Submission Score

Overall: 98/100 (Excellent)

- Relevance: 100/100 - Found 5/5 expected signals for relevance.
- Feasibility: 95/100 - Found 4/5 expected signals for feasibility.
- Agentic Design: 95/100 - Found 4/5 expected signals for agentic design.
- Evaluation: 100/100 - Found 5/5 expected signals for evaluation.
- Course Readiness: 100/100 - Found 5/5 expected signals for course readiness.

## Tool Trace

### clarify_brief

Audience: Kaggle beginners. Core problem: Students lose time turning rough AI ideas into focused demo-ready plans. Missing decisions to validate: data availability, evaluation metric, and final demo format.

### scope_mvp

MVP features: structured brief intake, multi-agent reasoning, shared memory, readiness scorecard, risk notes, and downloadable report.

### risk_check

- Output may be too generic if the user brief is vague.
- External model calls may fail without a configured API key.
- A strong submission needs evidence of agents, tools, memory, and evaluation.

### readiness_check

- Agent roles: PASS (5/6 signals)
- Tool use: PASS (4/4 signals)
- Memory: PASS (2/3 signals)
- Evaluation: PASS (4/4 signals)
- Gemini readiness: PASS (2/3 signals)
- Reproducibility: PASS (3/3 signals)

### pitch_pack

AI Agents Course Copilot helps Kaggle beginners turn 'Students lose time turning rough AI ideas into focused demo-ready plans' into a scoped, evaluated, and presentation-ready AI agent project.

## Discovery Agent

Provider: `offline-demo`

### Problem Frame
- Core pain: Students lose time turning rough AI ideas into focused demo-ready plans
- Primary users: Kaggle beginners
- Desired outcome: A demo-ready plan with a credible implementation path.
- Main assumption: users will trust the system more if every recommendation is linked to a clear rationale.
- Success metric: a user can move from vague idea to scoped demo plan in under 10 minutes.
- Smallest valuable demo: collect a brief, run specialized agents, produce a scorecard, and export a report.
- Evidence to show: agent roles, tool calls, shared memory, evaluation, and reproducible output.

## Product Strategy Agent

Provider: `offline-demo`

### Product Plan
- MVP: brief intake, multi-agent analysis, quality scorecard, and downloadable report.
- User journey: enter idea -> review agent outputs -> inspect risk score -> export final pitch.
- Stretch goal: add saved project history and compare multiple solution directions.
- Demo hook: show the same rough idea becoming a credible plan in one click.

## System Architect

Provider: `offline-demo`

### Architecture
- Input: structured project brief with problem, audience, constraints, and data sources.
- Orchestration: sequential specialist agents share context through a compact transcript.
- State: each agent output becomes shared memory for the next agent and evidence for the scorecard.
- Output: markdown sections for discovery, product, architecture, tools, evaluation, and pitch.
- LLM layer: Gemini adapter when `GOOGLE_API_KEY` exists; deterministic fallback otherwise.
- Reliability: offline mode keeps demos reproducible, while Gemini mode improves creativity and depth.
- Traceability: each section can be tied back to a role, a tool-like function, or a scorecard signal.

## Tool Builder

Provider: `offline-demo`

### Proposed Tools
- `clarify_brief(problem, audience)`: extracts assumptions and missing decisions.
- `scope_mvp(constraints)`: converts constraints into a buildable feature list.
- `agent_memory_update(agent_output)`: stores useful context for later agents.
- `risk_check(plan)`: flags vague claims, missing data, and demo failure points.
- `score_submission(outputs)`: rates relevance, feasibility, specificity, and demo strength.
- `readiness_check(outputs)`: verifies agents, tools, memory, evaluation, Gemini setup, and reproducibility.
- `pitch_pack(outputs)`: turns agent outputs into a 60-second presentation script.

## Evaluation Judge

Provider: `offline-demo`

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

## Pitch Agent

Provider: `offline-demo`

### Pitch
AI Agents Course Copilot helps Kaggle beginners transform "Students lose time turning rough AI ideas into focused demo-ready plans" into a focused product plan.
The demo shows a team of agents framing the problem, prioritizing an MVP, designing the architecture,
proposing tools, judging quality, and producing a final pitch. It is practical, explainable,
and runnable even without an API key.

### Demo Script
1. Enter the project brief.
2. Run the agent team.
3. Show how each specialist improves the plan.
4. Show the quality scorecard and risk notes.
5. End with the exported report as the submission artifact.
