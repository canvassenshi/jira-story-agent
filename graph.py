from langgraph.graph import StateGraph, END

from state import AgentState
from nodes.requirements import requirements_node
from nodes.planner import planner_node
from nodes.review import review_node
from nodes.stories import stories_node


def route_after_review(state: AgentState) -> str:
    """
    Loop back to the planner if the review rejected the plan and we still
    have revision budget left. Otherwise move on to story generation
    (either because it was approved, or because we hit max_revisions and
    are cutting our losses rather than looping forever).
    """
    if state["approved"]:
        return "stories"
    if state["revision_count"] >= state["max_revisions"]:
        return "stories"
    return "planner"


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("requirements", requirements_node)
    graph.add_node("planner", planner_node)
    graph.add_node("review", review_node)
    graph.add_node("stories", stories_node)

    graph.set_entry_point("requirements")

    graph.add_edge("requirements", "planner")
    graph.add_edge("planner", "review")

    graph.add_conditional_edges(
        "review",
        route_after_review,
        {
            "planner": "planner",
            "stories": "stories",
        },
    )

    graph.add_edge("stories", END)

    return graph.compile()
