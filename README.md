# StudyFlow AI: A Multi-Agent System for Personalized Learning Plans

StudyFlow AI is a Gemini-ready multi-agent learning assistant that helps students create personalized study plans based on their goal, current level, available time, preferred learning style, and constraints.

Instead of producing a generic study recommendation, the app uses a team of specialized agents, shared memory, tool traces, evaluation scoring, and report export to create a structured learning roadmap.

## Why This Fits The Assignment

- Uses multiple specialized agents instead of one generic prompt
- Maintains shared memory across the agent workflow
- Uses explicit tool-like functions with traceable outputs
- Produces a personalized learning path, weekly schedule, practice plan, risk review, and final report
- Evaluates the plan across personalization, feasibility, practice quality, agentic design, and progress evaluation
- Supports Gemini through the Google Gen AI SDK
- Runs in deterministic offline mode for reliable demos and reproducible notebook execution

## Agent Team

- Learner Profile Agent: understands the learner goal, profile, level, constraints, and success criteria
- Curriculum Planner Agent: breaks the goal into modules, prerequisites, milestones, and outcomes
- Schedule Builder Agent: creates a weekly schedule based on time budget and duration
- Practice Coach Agent: recommends practice tasks, review habits, and accountability checkpoints
- Progress Evaluation Agent: checks feasibility, measurability, risks, and adaptation rules
- Study Plan Presenter Agent: summarizes the final personalized plan and presentation script

## Tool Trace

- `assess_learner_profile()`
- `build_learning_path()`
- `create_weekly_schedule()`
- `recommend_practice_tasks()`
- `risk_check()`
- `readiness_check()`
- `export_study_plan()`

## Project Structure

```text
project/
  README.md
  requirements.txt
  .env.example
  src/studyflow_ai/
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
cd C:\Users\erand.kurtaliqi\Desktop\hackathon
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run src\studyflow_ai\app.py
```

## Optional Gemini Setup

Create a `.env` file:

```text
GOOGLE_API_KEY=your_google_ai_studio_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Without `GOOGLE_API_KEY`, StudyFlow AI runs in deterministic demo mode.

## CLI Demo

```powershell
python -m src.studyflow_ai.cli --learning-goal "Learn AI agents and build a small study assistant" --learner-profile "Kaggle beginner with basic Python knowledge" --hours-per-week 5 --duration-weeks 4 --offline --export studyflow_report.md
```

## Test

```powershell
pytest
```

## Suggested Kaggle Submission Text

Title: **StudyFlow AI: A Multi-Agent System for Personalized Learning Plans**

Description:

> StudyFlow AI helps learners turn a learning goal into a personalized weekly study plan. It uses specialized agents for learner profiling, curriculum planning, scheduling, practice coaching, progress evaluation, and final presentation. The system demonstrates shared memory, tool-like functions, Gemini readiness, reproducible offline execution, scoring, and report generation.
