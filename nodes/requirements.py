from pathlib import Path

from state import AgentState, StructuredRequirement
from utils.llm import get_structured_llm

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "requirements.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text()


def requirements_node(state: AgentState) -> dict:
    llm = get_structured_llm(StructuredRequirement)
    prompt = PROMPT_TEMPLATE.format(raw_requirement=state["raw_requirement"])
    result: StructuredRequirement = llm.invoke(prompt)
    return {"structured_requirement": result.model_dump()}
