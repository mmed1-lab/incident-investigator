from pydantic import BaseModel, Field


class ExtractedIndicator(BaseModel):
    indicator_type: str = Field(
        description="Type of indicator: IP_ADDRESS, DOMAIN, HASH, USERNAME, etc."
    )
    value: str = Field(
        description="Extracted indicator value"
    )
    context: str = Field(
        description="Where and why this indicator appeared"
    )


class SuspiciousPattern(BaseModel):
    pattern: str = Field(
        description="Description of the suspicious activity"
    )
    related_alert_ids: list[str] = Field(
        description="IDs of alerts related to this pattern"
    )
    explanation: str = Field(
        description="Why this activity deserves investigation"
    )


class EventCorrelation(BaseModel):
    related_alert_ids: list[str]
    relationship: str
    explanation: str


class IncidentAnalysis(BaseModel):
    incident_summary: str

    extracted_indicators: list[ExtractedIndicator]

    suspicious_patterns: list[SuspiciousPattern]

    event_correlations: list[EventCorrelation]

    attack_hypotheses: list[str]

    missing_information: list[str]

    requires_threat_intelligence: bool

    threat_intelligence_questions: list[str]

    limitations: list[str]