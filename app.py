import json
import sys

from config import MAX_REVISIONS
from graph import build_graph


def run(raw_requirement: str) -> dict:
    app = build_graph()

    initial_state = {
        "raw_requirement": raw_requirement,
        "structured_requirement": None,
        "plan": None,
        "review_feedback": None,
        "approved": False,
        "revision_count": 0,
        "max_revisions": MAX_REVISIONS,
        "stories": None,
    }

    final_state = app.invoke(initial_state)
    return final_state


def main():
    if len(sys.argv) > 1:
        raw_requirement = " ".join(sys.argv[1:])
    else:
        raw_requirement = input("Describe what you need built: ").strip()

    final_state = run(raw_requirement)

    print("\n=== Structured requirement ===")
    print(json.dumps(final_state["structured_requirement"], indent=2))

    print(f"\n=== Final plan (after {final_state['revision_count']} revision(s), approved={final_state['approved']}) ===")
    print(final_state["plan"])

    print("\n=== Jira stories ===")
    print(json.dumps(final_state["stories"], indent=2))


if __name__ == "__main__":
    main()
