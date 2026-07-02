from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.studyflow_ai.agents import LearningPlanBrief, run_workflow
from src.studyflow_ai.evaluation import overall_score, score_label, score_outputs
from src.studyflow_ai.llm import GeminiClient
from src.studyflow_ai.report import build_report


try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

st.set_page_config(page_title="StudyFlow AI", page_icon="*", layout="wide")

st.title("StudyFlow AI")
st.caption("A multi-agent system for personalized learning plans with memory, tools, scoring, and report export.")

with st.sidebar:
    st.header("Agent Team")
    st.write("Learner Profile")
    st.write("Curriculum Planner")
    st.write("Schedule Builder")
    st.write("Practice Coach")
    st.write("Progress Evaluation")
    st.write("Study Plan Presenter")
    use_gemini = st.toggle("Use Gemini when API key is available", value=True)

learning_goal = st.text_area(
    "Learning goal",
    value="Learn the fundamentals of AI agents and build a small agent-based study assistant.",
    height=100,
)
learner_profile = st.text_input("Learner profile", value="Kaggle beginner with basic Python knowledge")
current_level = st.selectbox("Current level", ["Beginner", "Intermediate", "Advanced"], index=0)
left_input, right_input = st.columns(2)
hours_per_week = left_input.number_input("Hours per week", min_value=1, max_value=80, value=5)
duration_weeks = right_input.number_input("Duration in weeks", min_value=1, max_value=52, value=4)
learning_style = st.text_input("Preferred learning style", value="Short explanations, hands-on exercises, and weekly review.")
known_resources = st.text_input("Known resources", value="Kaggle notebooks, course notes, and Google AI documentation.")
constraints = st.text_area("Constraints", value="The plan must be realistic, measurable, and easy to follow alongside school or work.")
desired_outcome = st.text_input("Desired outcome", value="A personalized weekly study plan with milestones, practice tasks, and progress checks.")
risk_tolerance = st.selectbox("Risk tolerance", ["Low", "Medium", "High"], index=1)

if st.button("Run agent team", type="primary"):
    brief = LearningPlanBrief(
        learning_goal=learning_goal,
        learner_profile=learner_profile,
        current_level=current_level,
        hours_per_week=int(hours_per_week),
        duration_weeks=int(duration_weeks),
        learning_style=learning_style,
        known_resources=known_resources,
        constraints=constraints,
        desired_outcome=desired_outcome,
        risk_tolerance=risk_tolerance,
    )
    llm = GeminiClient() if use_gemini else None

    with st.spinner("Agents are collaborating..."):
        outputs = run_workflow(brief, llm=llm)
        scores = score_outputs(outputs)
        report = build_report(brief, outputs)

    score = overall_score(scores)
    left, middle, right = st.columns(3)
    left.metric("Overall score", f"{score}/100", score_label(score))
    middle.metric("Agents", len(outputs))
    right.metric("Mode", outputs[0]["provider"] if outputs else "unknown")

    tab_outputs, tab_scorecard, tab_export = st.tabs(["Agent outputs", "Scorecard", "Export"])

    with tab_outputs:
        for output in outputs:
            with st.container(border=True):
                st.subheader(output["agent"])
                st.caption(output["provider"])
                st.markdown(output["content"])

    with tab_scorecard:
        for item in scores:
            st.progress(item.value, text=f"{item.name}: {item.value}/100")
            st.caption(item.rationale)

    with tab_export:
        st.download_button(
            "Download Kaggle report",
            data=report,
            file_name="studyflow_ai_learning_plan_report.md",
            mime="text/markdown",
        )
        st.markdown(report)
