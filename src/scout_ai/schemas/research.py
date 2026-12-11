from pydantic import BaseModel, Field


class ResearchPlan(BaseModel):
    requires_research: bool = Field(
        description="Whether the question requires current or external research."
    )

    research_queries: list[str] = Field(
        description="A list of specific web search queries. Empty if research is unnecessary."
    )

    reason: str = Field(
        description="Brief explanation for the research decision."
    )
