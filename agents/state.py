from typing import Any, TypedDict


class InvestigationState(TypedDict, total=False):
    # Original input
    incident_data: dict[str, Any]

    # Incident Analysis Agent output
    incident_analysis: dict[str, Any]

    # Threat Intelligence Agent output
    threat_intelligence: dict[str, Any]

    # Investigation and supervisor decisions
    investigation_questions: list[str]
    next_action: str

    # Report Writer Agent output
    report: str

    # Workflow errors
    errors: list[str]