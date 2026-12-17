from pydantic import BaseModel, Field


class ThreatSearchQuery(BaseModel):
    indicator: str = Field(
        description="The indicator or subject being investigated"
    )

    query: str = Field(
        description="The search query to send to Tavily"
    )


class ThreatFinding(BaseModel):
    indicator: str = Field(
        description="The indicator associated with this finding"
    )

    finding: str = Field(
        description="Information discovered during external research"
    )

    relevance: str = Field(
        description="Why this information is relevant to the incident"
    )

    source_title: str = Field(
        description="Title of the source"
    )

    source_url: str = Field(
        description="URL of the source"
    )

    confidence: str = Field(
        description="Confidence in the finding: HIGH, MEDIUM, or LOW"
    )


class ThreatIntelligenceReport(BaseModel):

    research_summary: str

    investigated_indicators: list[str]

    findings: list[ThreatFinding]

    relevant_attack_techniques: list[str]

    recommendations: list[str]

    unresolved_questions: list[str]

    limitations: list[str]
    
    
class ThreatSearchPlan(BaseModel):
    queries: list[ThreatSearchQuery]