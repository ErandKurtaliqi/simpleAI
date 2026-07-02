from __future__ import annotations

import argparse

from .agents import LearningPlanBrief, run_workflow
from .llm import GeminiClient
from .report import build_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the StudyFlow AI personalized learning plan workflow.")
    parser.add_argument("--learning-goal", required=True)
    parser.add_argument("--learner-profile", required=True)
    parser.add_argument("--current-level", default="Beginner")
    parser.add_argument("--hours-per-week", type=int, default=5)
    parser.add_argument("--duration-weeks", type=int, default=4)
    parser.add_argument("--learning-style", default="Balanced: short lessons, practice tasks, and weekly review.")
    parser.add_argument("--known-resources", default="No fixed resources yet.")
    parser.add_argument("--constraint", default="Plan must be realistic, measurable, and easy to follow.")
    parser.add_argument("--desired-outcome", default="A personalized learning plan with weekly milestones and practice tasks.")
    parser.add_argument("--risk-tolerance", default="Medium")
    parser.add_argument("--export", help="Optional path for a markdown report.")
    parser.add_argument("--offline", action="store_true", help="Force deterministic demo mode.")
    args = parser.parse_args()

    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass

    brief = LearningPlanBrief(
        learning_goal=args.learning_goal,
        learner_profile=args.learner_profile,
        current_level=args.current_level,
        hours_per_week=args.hours_per_week,
        duration_weeks=args.duration_weeks,
        learning_style=args.learning_style,
        known_resources=args.known_resources,
        constraints=args.constraint,
        desired_outcome=args.desired_outcome,
        risk_tolerance=args.risk_tolerance,
    )
    llm = None if args.offline else GeminiClient()
    outputs = run_workflow(brief, llm=llm)

    for output in outputs:
        print(f"\n# {output['agent']} ({output['provider']})\n")
        print(output["content"])

    if args.export:
        with open(args.export, "w", encoding="utf-8") as report_file:
            report_file.write(build_report(brief, outputs))
        print(f"\nReport exported to {args.export}")


if __name__ == "__main__":
    main()
