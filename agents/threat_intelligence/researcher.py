import ipaddress
import json

from langchain_core.prompts import ChatPromptTemplate
from langchain_tavily import TavilySearch

from agents.threat_intelligence.schemas import (
    ThreatSearchQuery,
    ThreatFinding,
    ThreatIntelligenceReport,
    ThreatSearchPlan
)

from agents.threat_intelligence.prompts import (
    QUERY_GENERATION_PROMPT,
    FINDINGS_ANALYSIS_PROMPT,
)


def is_researchable_ip(value: str) -> bool:
    """
    Prevent searches for private, reserved or special-use IP addresses.
    """
    try:
        ip = ipaddress.ip_address(value)
        return ip.is_global
    except ValueError:
        return True


def create_threat_researcher(llm):

    tavily = TavilySearch(
        max_results=5,
        topic="general",
        search_depth="basic",
        include_answer=False,
        include_raw_content=True,
    )

    query_prompt = ChatPromptTemplate.from_messages([
        ("system", QUERY_GENERATION_PROMPT),
        (
            "human",
            """
            Incident analysis:

            {incident_analysis}

            Generate the relevant search queries.
            """
        ),
    ])

    findings_prompt = ChatPromptTemplate.from_messages([
        ("system", FINDINGS_ANALYSIS_PROMPT),
        (
            "human",
            """
            Incident analysis:
            {incident_analysis}

            Executed searches and retrieved results:
            {search_results}

            Generate the threat intelligence report.
            """
        ),
    ])

    query_generator = (
        query_prompt
        | llm.with_structured_output(
            ThreatSearchPlan
        )
    )

    findings_analyzer = (
        findings_prompt
        | llm.with_structured_output(
            ThreatIntelligenceReport
        )
    )

    def research(incident_analysis: dict):

        # Step 1: Generate search queries
        queries = query_generator.invoke({
            "incident_analysis": json.dumps(
                incident_analysis,
                ensure_ascii=False
            )
        })

        # Step 2: Execute searches
        search_results = []

        for item in queries.queries:

            # Do not search reserved/private IP indicators
            if not is_researchable_ip(item.indicator):
                continue

            try:
                result = tavily.invoke({
                    "query": item.query
                })

                search_results.append({
                    "indicator": item.indicator,
                    "query": item.query,
                    "results": result.get("results", [])
                })

            except Exception as exc:
                search_results.append({
                    "indicator": item.indicator,
                    "query": item.query,
                    "error": str(exc),
                    "results": []
                })

        # Step 3: Analyze retrieved information
        report = findings_analyzer.invoke({
            "incident_analysis": json.dumps(
                incident_analysis,
                ensure_ascii=False
            ),
            "search_results": json.dumps(
                search_results,
                ensure_ascii=False
            )
        })

        return report

    return research