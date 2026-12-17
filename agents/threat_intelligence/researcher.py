import ipaddress
import json
import logging

from langchain_core.prompts import ChatPromptTemplate
from langchain_tavily import TavilySearch

from agents.threat_intelligence.schemas import (
    ThreatIntelligenceReport,
    ThreatSearchPlan
)

from agents.threat_intelligence.prompts import (
    QUERY_GENERATION_PROMPT,
    FINDINGS_ANALYSIS_PROMPT,
)

logger = logging.getLogger(__name__)


def is_public_ip(value: str) -> bool:
    """
    Return True only if value is a globally routable IP address.
    Non-IP indicators are not filtered by this function.
    """
    try:
        ip = ipaddress.ip_address(value.strip())
        return ip.is_global
    except ValueError:
        return False


def is_ip_indicator(value: str) -> bool:
    """Check whether the indicator is an IP address."""
    try:
        ipaddress.ip_address(value.strip())
        return True
    except ValueError:
        return False


def create_threat_researcher(llm):

    # Tavily web search tool
    tavily = TavilySearch(
        max_results=5,
        topic="general",
        search_depth="advanced",
        include_answer=True,
        include_raw_content=True,
    )

    # STEP 1: Generate search queries
    query_prompt = ChatPromptTemplate.from_messages([
        ("system", QUERY_GENERATION_PROMPT),
        (
            "human",
            """
            Original incident data:
            {incident_data}

            Incident analysis:
            {incident_analysis}

            Generate relevant web search queries.
            """
        ),
    ])

    # STEP 2: Analyze the search results
    findings_prompt = ChatPromptTemplate.from_messages([
        ("system", FINDINGS_ANALYSIS_PROMPT),
        (
            "human",
            """
            Original incident data:
            {incident_data}

            Incident analysis:
            {incident_analysis}

            Executed searches and retrieved web results:
            {search_results}

            Analyze the retrieved information and generate
            the threat intelligence report.
            """
        ),
    ])

    query_generator = (
        query_prompt
        | llm.with_structured_output(ThreatSearchPlan)
    )

    findings_analyzer = (
        findings_prompt
        | llm.with_structured_output(ThreatIntelligenceReport)
    )

    def research(
        incident_data: dict,
        incident_analysis: dict
    ):

        # ----------------------------------
        # STEP 1: Generate search queries
        # ----------------------------------

        query_plan = query_generator.invoke({
            "incident_data": json.dumps(
                incident_data,
                ensure_ascii=False
            ),
            "incident_analysis": json.dumps(
                incident_analysis,
                ensure_ascii=False
            )
        })

        search_results = []

        # ----------------------------------
        # STEP 2: Execute Tavily searches
        # ----------------------------------

        for item in query_plan.queries:

            indicator = item.indicator.strip()
            query = item.query.strip()

            # Skip IP reputation searches for non-public IPs.
            # Do not skip searches about attack techniques.
            if is_ip_indicator(indicator) and not is_public_ip(indicator):
                reputation_terms = (
                    "reputation",
                    "malicious ip",
                    "ip lookup",
                    "ip blacklist",
                    "ip address reputation",
                    "abuseipdb",
                    "virustotal",
                )

                if any(term in query.lower() for term in reputation_terms):
                    logger.info(
                        "Skipping non-public IP reputation search: %s",
                        indicator
                    )
                    continue

            try:
                logger.info("Executing Tavily search: %s", query)

                result = tavily.invoke({
                    "query": query
                })

                # Save the actual web results
                search_results.append({
                    "indicator": indicator,
                    "query": query,
                    "results": result.get("results", []),
                    "answer": result.get("answer", "")
                })

                logger.info(
                    "Tavily returned %d results for: %s",
                    len(result.get("results", [])),
                    query
                )

            except Exception:
                logger.exception(
                    "Tavily search failed for query: %s",
                    query
                )

                search_results.append({
                    "indicator": indicator,
                    "query": query,
                    "results": [],
                    "error": "External search failed."
                })

        # ----------------------------------
        # STEP 3: Analyze retrieved results
        # ----------------------------------

        logger.info("Number of searches: %s", len(search_results))

        logger.info(
            "Total search results: %s",
            sum(len(item.get("results", [])) for item in search_results)
        )

        logger.info("Sending search results to Gemini...")
        report = findings_analyzer.invoke({
            "incident_data": json.dumps(
                incident_data,
                ensure_ascii=False
            ),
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