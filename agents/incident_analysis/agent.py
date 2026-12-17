from agents.state import InvestigationState
from agents.incident_analysis.analyzer import analyze_incident


def create_incident_analysis_agent(llm):

    def incident_analysis_node(
        state: InvestigationState
    ) -> dict:

        incident_data = state["incident_data"]

        analysis = analyze_incident(
            llm=llm,
            incident_data=incident_data
        )

        return {
            "incident_analysis": analysis.model_dump()
        }

    return incident_analysis_node