from agents.state import InvestigationState
from agents.threat_intelligence.researcher import (
    create_threat_researcher
)


def create_threat_intelligence_agent(llm):

    researcher = create_threat_researcher(llm)

    def threat_intelligence_node(
        state: InvestigationState
    ) -> dict:

        incident_data = state.get("incident_data")
        incident_analysis = state.get("incident_analysis")

        if not incident_data:
            raise ValueError(
                "Incident data is required for threat research."
            )

        if not incident_analysis:
            raise ValueError(
                "Incident analysis is required before threat research."
            )

        # Execute threat intelligence research
        report = researcher(
            incident_data,
            incident_analysis
        )

        return {
            "threat_intelligence": report.model_dump()
        }

    return threat_intelligence_node