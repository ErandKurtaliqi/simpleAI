from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ai_agents_copilot.agents import ProjectBrief, run_workflow
from src.ai_agents_copilot.evaluation import overall_score, score_label, score_outputs
from src.ai_agents_copilot.llm import GeminiClient
from src.ai_agents_copilot.report import build_report


try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

st.set_page_config(page_title="AI Agents Course Copilot", page_icon="*", layout="wide")

st.title("AI Agents Course Copilot")
st.caption("A Gemini-ready multi-agent workflow with scoring, risk review, and exportable Kaggle report.")

with st.sidebar:
    st.header("Agent Team")
    st.write("Discovery")
    st.write("Product Strategy")
    st.write("System Architect")
    st.write("Tool Builder")
    st.write("Evaluation Judge")
    st.write("Pitch")
    use_gemini = st.toggle("Use Gemini when API key is available", value=True)

problem = st.text_area(
    "Problem",
    value="Students lose time turning rough AI ideas into focused, demo-ready plans.",
    height=100,
)
audience = st.text_input("Audience", value="students and early-stage builders")
constraints = st.text_area("Constraints", value="Must be understandable in a 3-minute demo and buildable in a short course project.")
data_sources = st.text_input("Data sources", value="User brief, project notes, and public knowledge")
desired_outcome = st.text_input("Desired outcome", value="A polished Kaggle submission with a credible agentic architecture.")
risk_tolerance = st.selectbox("Risk tolerance", ["Low", "Medium", "High"], index=1)

if st.button("Run agent team", type="primary"):
    brief = ProjectBrief(
        problem=problem,
        audience=audience,
        constraints=constraints,
        data_sources=data_sources,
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
            file_name="ai_agents_course_copilot_report.md",
            mime="text/markdown",
        )
        st.markdown(report)
