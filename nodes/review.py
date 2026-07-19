from pathlib import Path

from state import AgentState, ReviewOutput
from utils.llm import get_structured_llm

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "review.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text()


def review_node(state: AgentState) -> dict:
    llm = get_structured_llm(ReviewOutput)
    prompt = PROMPT_TEMPLATE.format(
        structured_requirement=state["structured_requirement"],
        plan=state["plan"],
    )
    result: ReviewOutput = llm.invoke(prompt)

    return {
        "approved": result.approved,
        "review_feedback": result.feedback,
    }
