from src.studyflow_ai import LearningPlanBrief, build_report, run_workflow, score_outputs


def test_workflow_returns_all_agent_outputs() -> None:
    brief = LearningPlanBrief(
        learning_goal="Learn AI agents and build a study assistant.",
        learner_profile="course students with basic Python knowledge",
    )

    outputs = run_workflow(brief, llm=None)

    assert len(outputs) == 6
    assert {output["provider"] for output in outputs} == {"offline-demo"}
    assert all(output["content"] for output in outputs)


def test_workflow_includes_pitch_agent() -> None:
    brief = LearningPlanBrief(
        learning_goal="Create a beginner-friendly AI agents learning plan.",
        learner_profile="Kaggle beginners",
    )

    outputs = run_workflow(brief, llm=None)

    assert outputs[-1]["agent"] == "Study Plan Presenter Agent"
    assert "Demo Script" in outputs[-1]["content"]


def test_scorecard_and_report_are_generated() -> None:
    brief = LearningPlanBrief(
        learning_goal="Learn how to evaluate AI agent study projects.",
        learner_profile="Kaggle beginners",
    )

    outputs = run_workflow(brief, llm=None)
    scores = score_outputs(outputs)
    report = build_report(brief, outputs)

    assert len(scores) == 5
    assert "Learning Plan Score" in report
    assert "Progress Evaluation Agent" in report
