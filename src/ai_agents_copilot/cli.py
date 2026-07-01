from __future__ import annotations

import argparse

from .agents import ProjectBrief, run_workflow
from .llm import GeminiClient
from .report import build_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the AI Agents Course Copilot workflow.")
    parser.add_argument("--problem", required=True)
    parser.add_argument("--audience", required=True)
    parser.add_argument("--constraint", default="Buildable in a short course demo.")
    parser.add_argument("--data-sources", default="User-provided notes and public knowledge.")
    parser.add_argument("--desired-outcome", default="A demo-ready plan with a credible implementation path.")
    parser.add_argument("--risk-tolerance", default="Medium")
    parser.add_argument("--export", help="Optional path for a markdown report.")
    parser.add_argument("--offline", action="store_true", help="Force deterministic demo mode.")
    args = parser.parse_args()

    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass

    brief = ProjectBrief(
        problem=args.problem,
        audience=args.audience,
        constraints=args.constraint,
        data_sources=args.data_sources,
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
