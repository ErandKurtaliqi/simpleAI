# AI Agents Course Copilot

An AI-agent project for the Kaggle / Google **5-Day AI Agents Intensive** style assignment.

The app uses a team of specialized agents to turn a rough AI project idea into a practical build plan, evaluation scorecard, tool trace, risk review, and short pitch. It is ready for Gemini through the Google Gen AI SDK, but it also includes deterministic demo mode so the project works without an API key.

## Why This Fits The Assignment

- Shows multiple specialized agents instead of one generic prompt
- Maintains shared memory across the agent workflow
- Uses explicit tool-like functions with traceable outputs
- Includes an automated readiness check for agents, tools, memory, evaluation, Gemini setup, and reproducibility
- Produces a transparent scorecard for relevance, feasibility, agentic design, evaluation quality, and course readiness
- Exports a markdown report that can be attached to a Kaggle notebook or project submission
- Runs offline for reproducible review, while supporting Gemini for richer output

## Agent Team

- Discovery Agent: frames the problem, assumptions, users, and success criteria
- Product Strategy Agent: scopes the MVP, stretch goals, journey, and demo narrative
- System Architect: explains workflow, state, integrations, and reliability
- Tool Builder: documents tool-like functions and failure handling
- Evaluation Judge: scores quality and identifies failure modes
- Pitch Agent: creates the final presentation script

## Project Structure

```text
project/
  README.md
  requirements.txt
  .env.example
  src/ai_agents_copilot/
    agents.py
    app.py
    cli.py
    evaluation.py
    llm.py
    memory.py
    report.py
    tools.py
  tests/
    test_workflow.py
  notebooks/
    kaggle_ai_agents_assignment.ipynb
```

## Quick Start

```powershell
cd <project-folder>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run src\ai_agents_copilot\app.py
```

## Optional Gemini Setup

Create a `.env` file:

```text
GOOGLE_API_KEY=your_google_ai_studio_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Without `GOOGLE_API_KEY`, the app runs in deterministic demo mode.

## CLI Demo

```powershell
python -m src.ai_agents_copilot.cli --problem "Students waste time choosing the right AI project scope" --audience "Kaggle beginners" --constraint "Build in one weekend" --export course_report.md
```

## Test

```powershell
pytest
```

## Suggested Kaggle Submission Angle

Title: **AI Agents Course Copilot**

Short description:

> A multi-agent Gemini-ready assistant that helps learners convert vague AI ideas into scoped, testable, demo-ready product plans. It uses specialized agents for discovery, product strategy, architecture, tool design, evaluation, and pitching, then grades the result with a transparent scorecard and exports a Kaggle-ready report.
