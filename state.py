from typing import List, Optional, TypedDict
from pydantic import BaseModel, Field


# ---------- Structured output schemas (one per LLM-calling node) ----------

class StructuredRequirement(BaseModel):
    """Normalized version of whatever the user typed in."""
    goal: str = Field(description="One-sentence statement of what the user wants built")
    scope: List[str] = Field(description="Concrete in-scope capabilities/features")
    out_of_scope: List[str] = Field(default_factory=list, description="Explicitly excluded items, if any")
    constraints: List[str] = Field(default_factory=list, description="Technical, timeline, or business constraints")
    open_questions: List[str] = Field(default_factory=list, description="Ambiguities worth flagging back to the user")


class PlanOutput(BaseModel):
    plan_summary: str = Field(description="2-3 sentence summary of the implementation approach")
    milestones: List[str] = Field(description="Ordered, concrete implementation milestones")
    risks: List[str] = Field(default_factory=list, description="Key risks or unknowns in this plan")


class ReviewOutput(BaseModel):
    approved: bool = Field(description="True only if the plan is ready to convert into stories as-is")
    severity: str = Field(description="'none' | 'minor' | 'major' — how serious the gaps are")
    feedback: List[str] = Field(default_factory=list, description="Specific, actionable feedback the planner should address")


class JiraStory(BaseModel):
    title: str
    description: str
    acceptance_criteria: List[str]
    story_points: Optional[int] = Field(default=None, description="Rough estimate, 1-13 fibonacci-ish")
    priority: str = Field(default="Medium", description="Low | Medium | High")
    labels: List[str] = Field(default_factory=list)


class StoriesOutput(BaseModel):
    stories: List[JiraStory]


# ---------- Graph state ----------

class AgentState(TypedDict):
    # input
    raw_requirement: str

    # requirements node output
    structured_requirement: Optional[dict]

    # plan <-> review loop
    plan: Optional[str]
    review_feedback: Optional[List[str]]
    approved: bool
    revision_count: int
    max_revisions: int

    # final output
    stories: Optional[List[dict]]
