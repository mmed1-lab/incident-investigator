
from langgraph.graph import StateGraph, START, END

from agents.state import InvestigationState

from agents.incident_analysis.agent import (
    create_incident_analysis_agent
)

from agents.threat_intelligence.agent import (
    create_threat_intelligence_agent
)

from agents.report_writer.agent import (
    create_report_writer_agent
)


def create_supervisor(llm):

    # 1. Create the three agents
    incident_analysis_agent = create_incident_analysis_agent(llm)
    threat_intelligence_agent = create_threat_intelligence_agent(llm)
    report_writer_agent = create_report_writer_agent(llm)

    # 2. Define the supervisor node
    def supervisor_node(state: InvestigationState) -> dict:

        if not state.get("incident_analysis"):
            return {"next_action": "incident_analysis"}

        if not state.get("threat_intelligence"):
            return {"next_action": "threat_intelligence"}

        if not state.get("report"):
            return {"next_action": "report_writer"}

        return {"next_action": "finish"}

    # 3. Define the routing function
    def route_next_agent(state: InvestigationState):

        next_action = state.get("next_action")

        if next_action == "incident_analysis":
            return "incident_analysis"

        if next_action == "threat_intelligence":
            return "threat_intelligence"

        if next_action == "report_writer":
            return "report_writer"

        return END

    # 4. Create the graph
    workflow = StateGraph(InvestigationState)

    # 5. Register the nodes
    workflow.add_node("supervisor", supervisor_node)

    workflow.add_node(
        "incident_analysis",
        incident_analysis_agent
    )

    workflow.add_node(
        "threat_intelligence",
        threat_intelligence_agent
    )

    workflow.add_node(
        "report_writer",
        report_writer_agent
    )

    # 6. Define the workflow edges
    workflow.add_edge(START, "supervisor")

    workflow.add_conditional_edges(
        "supervisor",
        route_next_agent,
        {
            "incident_analysis": "incident_analysis",
            "threat_intelligence": "threat_intelligence",
            "report_writer": "report_writer",
            END: END
        }
    )

    # After each agent, return control to the supervisor
    workflow.add_edge("incident_analysis", "supervisor")
    workflow.add_edge("threat_intelligence", "supervisor")
    workflow.add_edge("report_writer", "supervisor")

    # 7. Compile the graph
    return workflow.compile()
