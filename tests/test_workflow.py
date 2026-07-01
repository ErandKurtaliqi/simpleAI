from src.ai_agents_copilot import ProjectBrief, build_report, run_workflow, score_outputs


def test_workflow_returns_all_agent_outputs() -> None:
    brief = ProjectBrief(
        problem="Teams need a fast way to turn rough ideas into demos.",
        audience="course students",
    )

    outputs = run_workflow(brief, llm=None)

    assert len(outputs) == 6
    assert {output["provider"] for output in outputs} == {"offline-demo"}
    assert all(output["content"] for output in outputs)


def test_workflow_includes_pitch_agent() -> None:
    brief = ProjectBrief(
        problem="New Kaggle users need help planning their first agent app.",
        audience="Kaggle beginners",
    )

    outputs = run_workflow(brief, llm=None)

    assert outputs[-1]["agent"] == "Pitch Agent"
    assert "Demo Script" in outputs[-1]["content"]


def test_scorecard_and_report_are_generated() -> None:
    brief = ProjectBrief(
        problem="Teams need a stronger way to evaluate agent app ideas.",
        audience="Kaggle beginners",
    )

    outputs = run_workflow(brief, llm=None)
    scores = score_outputs(outputs)
    report = build_report(brief, outputs)

    assert len(scores) == 5
    assert "Submission Score" in report
    assert "Evaluation Judge" in report
