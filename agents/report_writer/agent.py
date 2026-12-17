
import json

from langchain_core.prompts import ChatPromptTemplate

from agents.state import InvestigationState
from agents.report_writer.prompts import REPORT_WRITER_PROMPT


def create_report_writer_agent(llm):

    prompt = ChatPromptTemplate.from_messages([
        ("system", REPORT_WRITER_PROMPT),
        (
            "human",
            """
            Original incident data:
            {incident_data}

            Incident analysis:
            {incident_analysis}

            Threat intelligence:
            {threat_intelligence}

            Generate the final incident investigation report.
            """
        ),
    ])

    report_chain = prompt | llm

    def report_writer_node(state: InvestigationState) -> dict:

        incident_data = state.get("incident_data")
        incident_analysis = state.get("incident_analysis")
        threat_intelligence = state.get("threat_intelligence")

        if not incident_data:
            raise ValueError("Incident data is required.")

        if not incident_analysis:
            raise ValueError("Incident analysis is required.")

        if not threat_intelligence:
            raise ValueError("Threat intelligence is required.")

        response = report_chain.invoke({
            "incident_data": json.dumps(
                incident_data,
                indent=4,
                ensure_ascii=False
            ),
            "incident_analysis": json.dumps(
                incident_analysis,
                indent=4,
                ensure_ascii=False
            ),
            "threat_intelligence": json.dumps(
                threat_intelligence,
                indent=4,
                ensure_ascii=False
            ),
        })

        # Extract text from Gemini response
        content = response.content

        if isinstance(content, list):
            report = "\n".join(
                block["text"]
                for block in content
                if isinstance(block, dict)
                and block.get("type") == "text"
                and isinstance(block.get("text"), str)
            )
        else:
            report = content

        if not isinstance(report, str) or not report.strip():
            raise ValueError("The LLM did not return a valid text report.")

        return {
            "report": report
        }

    return report_writer_node
