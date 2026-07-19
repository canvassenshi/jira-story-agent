from pathlib import Path

from state import AgentState, PlanOutput
from utils.llm import get_structured_llm

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "planner.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text()


def _format_plan(plan: PlanOutput) -> str:
    milestones = "\n".join(f"- {m}" for m in plan.milestones)
    risks = "\n".join(f"- {r}" for r in plan.risks) or "- None identified"
    return (
        f"Summary: {plan.plan_summary}\n\n"
        f"Milestones:\n{milestones}\n\n"
        f"Risks:\n{risks}"
    )


def planner_node(state: AgentState) -> dict:
    llm = get_structured_llm(PlanOutput)

    feedback_section = ""
    if state.get("review_feedback"):
        feedback_lines = "\n".join(f"- {f}" for f in state["review_feedback"])
        feedback_section = (
            "This is a revision. Address this feedback from the previous review:\n"
            f"{feedback_lines}"
        )

    prompt = PROMPT_TEMPLATE.format(
        structured_requirement=state["structured_requirement"],
        feedback_section=feedback_section,
    )

    result: PlanOutput = llm.invoke(prompt)

    return {
        "plan": _format_plan(result),
        "revision_count": state.get("revision_count", 0) + 1,
    }
