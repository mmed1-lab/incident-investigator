from config.settings import get_llm
from agents.supervisor.supervisor import create_supervisor


class InvestigationService:

    def __init__(self):
        self.llm = get_llm()
        self.supervisor = create_supervisor(self.llm)

    def analyze_incident(self, incident_data: dict) -> dict:

        initial_state = {
            "incident_data": incident_data
        }

        result = self.supervisor.invoke(initial_state)

        return {
            "incident_analysis": result["incident_analysis"],
            "threat_intelligence": result["threat_intelligence"],
            "report": result["report"]
        }