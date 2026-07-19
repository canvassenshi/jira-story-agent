from pathlib import Path

from state import AgentState, StoriesOutput
from utils.llm import get_structured_llm

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "stories.txt"
PROMPT_TEMPLATE = PROMPT_PATH.read_text()


def stories_node(state: AgentState) -> dict:
    llm = get_structured_llm(StoriesOutput)
    prompt = PROMPT_TEMPLATE.format(
        structured_requirement=state["structured_requirement"],
        plan=state["plan"],
    )
    result: StoriesOutput = llm.invoke(prompt)

    return {"stories": [s.model_dump() for s in result.stories]}
