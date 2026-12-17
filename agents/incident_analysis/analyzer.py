"""
    1. receive an LLM instance.
    2. create a prompt containing the agent's instructions.
    3. configure the model to return an IncidentAnalysis structure.
    4. execute the analysis.
    5.  return a validated Pydantic result.
"""

from langchain_core.prompts import ChatPromptTemplate

from agents.incident_analysis.schemas import IncidentAnalysis
from agents.incident_analysis.prompts import (
    INCIDENT_ANALYSIS_SYSTEM_PROMPT,
    INCIDENT_ANALYSIS_HUMAN_PROMPT,
)


def create_incident_analyzer(llm):

    prompt = ChatPromptTemplate.from_messages([
        ("system", INCIDENT_ANALYSIS_SYSTEM_PROMPT),
        ("human", INCIDENT_ANALYSIS_HUMAN_PROMPT),
    ])

    structured_llm = llm.with_structured_output(
        IncidentAnalysis
    )

    analyzer = prompt | structured_llm

    return analyzer


def analyze_incident(llm, incident_data: dict):

    analyzer = create_incident_analyzer(llm)

    result = analyzer.invoke({
        "incident_data": incident_data
    })

    return result