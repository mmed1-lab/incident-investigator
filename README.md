# AI-Powered Multi-Agent Cybersecurity Incident Investigation and Reporting

> **Project:** AI-Powered Multi-Agent System for Cybersecurity Incident
> Investigation and Reporting\
> **Orchestration:** LangGraph\
> **Architecture:** Approach: --- one graph containing three
> specialized agent nodes and one supervisor\
> **Initial input:** A JSON file containing security alerts\
> **Project scope:** Investigation assistance and report generation,
> with a human responsible for security decisions

------------------------------------------------------------------------

## 1. Project Overview

Cybersecurity teams receive alerts from many sources, such as
authentication systems, firewalls, servers, endpoint protection
platforms, and network monitoring tools. An individual alert does not
always explain what happened. Analysts often need to examine several
events, determine whether they are related, research suspicious
indicators, assess the possible impact, and document their findings.

This work can be time-consuming, especially when information is spread
across different tools and sources.

This project proposes an **AI-powered multi-agent application** that
assists with the initial investigation of cybersecurity incidents. The
application accepts a JSON file containing security alerts, coordinates
three specialized AI agents, gathers relevant threat intelligence, and
produces a structured incident investigation report.

The system is designed to support a human security analyst. It does not
replace an analyst, prove that an attack occurred, or automatically make
changes to company infrastructure.

## 2. The Real-World Problem

Consider a medium-sized company that operates employee accounts,
workstations, internal servers, and an Internet-facing application.

Its security monitoring system produces the following alerts:

-   An unusually high number of failed login attempts against an
    administrator account.
-   A successful login associated with the same account and source IP
    address.
-   Suspicious outbound network traffic from an internal workstation.

Individually, these events may have several explanations. Together, they
may indicate an attempted or successful account compromise. However, the
alerts alone are not enough to confirm that conclusion.

A security analyst needs to:

1.  Read and understand the alerts.
2.  Identify suspicious patterns and relationships between events.
3.  Research relevant IP addresses, domains, vulnerabilities, and attack
    techniques.
4.  Compare external intelligence with the evidence available in the
    incident.
5.  Assess the potential severity and impact.
6.  Prepare a report explaining the observations, uncertainties, and
    recommended next steps.

**The problem we address:** How can we assist security analysts by
coordinating specialized AI agents to analyze incident data, enrich it
with threat intelligence, and produce a useful investigation report?

## 3. Proposed Solution

We will build a multi-agent system using **LangGraph**.

The application will receive an incident JSON file as its initial input.
A supervisor will coordinate three specialized agents:

1.  **Incident Analysis Agent** --- reads the incident data and
    identifies suspicious patterns and relationships between alerts.
2.  **Threat Intelligence Agent** --- researches relevant indicators and
    security context using external sources and tools.
3.  **Report Writer Agent** --- combines the investigation findings into
    a structured cybersecurity incident report.

The supervisor decides which agent should run and when. The agents
exchange information through a shared LangGraph state.

The final output is a report that helps a human analyst understand:

-   What was observed.
-   Why the activity may be suspicious.
-   What external information is relevant.
-   What is known, suspected, or still unknown.
-   What actions should be considered next.

## 4. Project Objectives

The main objectives are to:

-   Demonstrate a practical multi-agent application in the cybersecurity
    domain.
-   Use LangGraph to coordinate specialized agents through a graph-based
    workflow.
-   Read structured incident information from a JSON file.
-   Identify and correlate suspicious security events.
-   Enrich the investigation with external threat intelligence.
-   Assess potential risk while distinguishing evidence from
    assumptions.
-   Automatically generate a clear, structured incident report.
-   Demonstrate agent communication, coordination, and decision-making.

## 5. Scope and Assumptions

### 5.1 Initial scope

The first version will focus on investigating suspicious authentication
activity and possible account compromise in a company environment.

The input will be a JSON file containing security alerts. The system
will analyze the supplied information and, when useful, retrieve
additional context from external cybersecurity sources.

### 5.2 What the first version will do

-   Read one incident JSON file per investigation.
-   Extract relevant information from the alerts.
-   Identify suspicious patterns and possible relationships.
-   Search for relevant public threat intelligence.
-   Produce a structured report with findings and recommendations.
-   Preserve references to external sources used during research.

### 5.3 What the first version will not do

-   Continuously monitor a live company network.
-   Collect logs directly from production systems.
-   Guarantee that an incident or attack has occurred.
-   Automatically block IP addresses, disable accounts, or modify
    systems.
-   Replace a Security Operations Center (SOC) analyst.

These features could be considered in future versions, but they are
outside the initial project scope.

## 6. Input: Incident JSON File

As the investment portfolio in the original assignment is represented by
a JSON file, our cybersecurity application will represent an incident
using a JSON file.

The file contains incident metadata and a list of security alerts.

### 6.1 Example input

``` json
{
  "incident_id": "INC-2026-001",
  "company": "Example Company",
  "description": "Suspicious authentication and network activity",
  "created_at": "2026-12-17T08:45:00Z",
  "alerts": [
    {
      "alert_id": "ALT-001",
      "type": "FAILED_LOGIN",
      "username": "admin",
      "source_ip": "203.0.113.25",
      "timestamp": "2026-12-17T08:30:00Z",
      "count": 45
    },
    {
      "alert_id": "ALT-002",
      "type": "SUCCESSFUL_LOGIN",
      "username": "admin",
      "source_ip": "203.0.113.25",
      "timestamp": "2026-12-17T08:35:00Z"
    },
    {
      "alert_id": "ALT-003",
      "type": "SUSPICIOUS_TRAFFIC",
      "source_ip": "192.168.1.20",
      "destination_ip": "203.0.113.25",
      "timestamp": "2026-12-17T08:40:00Z"
    }
  ]
}
```

The addresses in this example are reserved for documentation and are not
real indicators of compromise.

### 6.2 Input fields

  -----------------------------------------------------------------------
  Field                               Description
  ----------------------------------- -----------------------------------
  `incident_id`                       Unique identifier for the incident

  `company`                           Organization associated with the
                                      incident

  `description`                       Short description of the incident

  `created_at`                        Time the incident record was
                                      created

  `alerts`                            Collection of security alerts

  `alert_id`                          Unique identifier for an alert

  `type`                              Type of event, such as failed login
                                      or suspicious traffic

  `username`                          Account associated with an
                                      authentication event, when
                                      applicable

  `source_ip`                         Source IP address reported by the
                                      event

  `destination_ip`                    Destination IP address, when
                                      applicable

  `timestamp`                         Time the event occurred

  `count`                             Number of repeated events, when
                                      applicable
  -----------------------------------------------------------------------

The schema can be extended as the project evolves. For example, future
inputs could include hostnames, file hashes, domains, ports, event
descriptions, and asset criticality.

## 7. Multi-Agent Architecture --- Approach 1

We will use **Approach 1: one LangGraph graph containing the supervisor
and the three specialized agents as nodes**.

Each agent has a specific responsibility. The supervisor coordinates the
workflow and decides which node should execute next.

This approach is suitable for the first version because it is easier to
understand, implement, test, and demonstrate than a hierarchical
architecture made of multiple subgraphs.

### 7.1 Architecture diagram

``` mermaid
flowchart TD
    A([Start: Incident JSON]) --> B[Supervisor]
    B --> C[Incident Analysis Agent]
    C --> D[Supervisor Decision]
    D -->|External research needed| E[Threat Intelligence Agent]
    D -->|Research not needed| F[Supervisor]
    E --> F
    F --> G[Report Writer Agent]
    G --> H([Final Incident Report])
```

The diagram represents the main workflow. The supervisor can make
routing decisions based on the information available in the shared
state. If additional investigation is needed, the workflow may return to
the relevant agent before report generation.

### 7.2 Agent responsibilities

#### A. Team Supervisor

**Role:** Coordinate and orchestrate the three specialized agents.

The supervisor is responsible for:

-   Receiving the investigation request and initial incident data.
-   Deciding which agent should execute next.
-   Passing the relevant context to the selected agent.
-   Checking whether external research is necessary.
-   Deciding whether the collected findings are sufficient.
-   Sending the investigation results to the Report Writer Agent.
-   Ending the workflow when the report is ready.

The supervisor does not perform all the analysis itself. Its main
responsibility is workflow coordination and routing.

**Example decision:** If the Incident Analysis Agent identifies an
external IP address that requires further investigation, the supervisor
routes the workflow to the Threat Intelligence Agent. If external
research is not relevant or possible, the supervisor can continue with
the available evidence while recording that limitation.

#### B. Incident Analysis Agent

**Role:** Analyze the incident data supplied in the JSON file.

Responsibilities:

-   Read and interpret the incident metadata and alerts.
-   Extract important indicators such as IP addresses, usernames,
    timestamps, and event types.
-   Identify repeated or unusual activities.
-   Correlate events using available attributes, such as account, IP
    address, and time.
-   Identify possible attack patterns.
-   Distinguish observed facts from hypotheses.
-   Identify missing information that would help the investigation.

**Example:** The agent observes many failed login attempts followed by a
successful login for the same account and source IP. It can flag this
sequence as consistent with a possible brute-force attempt followed by
successful authentication.

This is a hypothesis that requires further verification, not proof of
account compromise.

**Expected output:** A structured analysis containing:

-   Summary of observed events.
-   Extracted indicators.
-   Suspicious patterns and event relationships.
-   Possible explanations or attack hypotheses.
-   Missing information and limitations.
-   Whether external research would be useful.

#### C. Threat Intelligence Agent

**Role:** Enrich the incident investigation with relevant external
cybersecurity information.

This agent receives the indicators and questions identified during the
incident analysis.

Responsibilities:

-   Search for relevant information about IP addresses, domains, file
    hashes, or other indicators.
-   Retrieve relevant security advisories and vulnerability information
    when applicable.
-   Find documented attack techniques that may explain observed
    behavior.
-   Evaluate the relevance and credibility of retrieved sources.
-   Return findings with source references.
-   Clearly distinguish verified information from general contextual
    information.

**Potential tools and sources:**

  -----------------------------------------------------------------------
  Tool or source                      Purpose
  ----------------------------------- -----------------------------------
  Tavily Search                       Retrieve relevant web pages and
                                      cybersecurity information

  MITRE ATT&CK                        Research documented adversary
                                      tactics and techniques

  CISA                                Consult cybersecurity alerts and
                                      advisories

  NVD                                 Retrieve information about
                                      published vulnerabilities

  VirusTotal API (optional)           Consult reputation information for
                                      supported indicators
  -----------------------------------------------------------------------

Not every source needs to be queried for every incident. The agent
should select sources according to the indicators and investigation
questions.

**Expected output:** A structured threat intelligence summary
containing:

-   Indicators investigated.
-   Findings for each indicator.
-   Relevant attack techniques or vulnerabilities, if applicable.
-   Source names and URLs.
-   Confidence and limitations.
-   Information that could not be verified.

A search result mentioning an IP address does not, by itself, prove that
the IP is malicious. The agent must avoid making unsupported claims.

#### D. Report Writer Agent

**Role:** Produce the final cybersecurity incident investigation report.

This agent receives the original incident information, the incident
analysis, and any available threat intelligence findings.

Responsibilities:

-   Organize the information into a coherent report.
-   Summarize the incident for a reader who may not have followed the
    investigation.
-   Present the observed evidence and analysis.
-   Include relevant threat intelligence and references.
-   Explain potential impact and risk, with appropriate uncertainty.
-   Provide practical recommendations for the security team.
-   Clearly identify limitations and unresolved questions.

**Expected output:** A structured report, initially in Markdown, that
can later be exported to PDF.

## 8. Agent Interaction and Communication

The agents collaborate through a shared state managed by LangGraph.

The shared state is the common investigation context. It stores the
original input and the results produced by each agent.

### 8.1 Conceptual shared state

The state may contain the following fields:

  -----------------------------------------------------------------------
  State field                         Description
  ----------------------------------- -----------------------------------
  `incident_data`                     Original incident JSON content

  `incident_analysis`                 Findings produced by the Incident
                                      Analysis Agent

  `threat_intelligence`               Findings produced by the Threat
                                      Intelligence Agent

  `investigation_questions`           Questions that require further
                                      investigation

  `risk_assessment`                   Potential severity, impact, and
                                      supporting rationale

  `next_action`                       Supervisor routing decision

  `report`                            Final report generated by the
                                      Report Writer Agent

  `errors`                            Errors or limitations encountered
                                      during the workflow
  -----------------------------------------------------------------------

These are conceptual fields for the initial design. The final state
schema will be defined during implementation.

### 8.2 How communication works

1.  The application loads the JSON file and initializes the graph state.
2.  The supervisor starts the investigation workflow.
3.  The Incident Analysis Agent reads the incident data and writes its
    findings to the state.
4.  The supervisor examines those findings and decides whether external
    research is needed.
5.  If needed, the Threat Intelligence Agent uses the relevant
    indicators and investigation questions to perform research.
6.  The Threat Intelligence Agent writes its findings and source
    references to the state.
7.  The supervisor checks whether the available information is
    sufficient to produce the report.
8.  The Report Writer Agent reads the collected information and
    generates the report.
9.  The application returns the report to the user.

The agents do not need to communicate through direct conversations with
each other. They collaborate by reading and updating the shared
investigation state, while the supervisor controls the execution flow.

## 9. Decision-Making Strategy

The project should demonstrate that agents do more than execute fixed
text-generation tasks.

Each component uses a decision-making strategy appropriate to its
responsibility.

  -----------------------------------------------------------------------
  Component                           Decision-making strategy
  ----------------------------------- -----------------------------------
  Supervisor                          LLM-assisted routing constrained by
                                      predefined workflow conditions

  Incident Analysis Agent             Rule-based checks combined with
                                      LLM-assisted interpretation and
                                      correlation

  Threat Intelligence Agent           Indicator-driven search, source
                                      relevance evaluation, and evidence
                                      assessment

  Report Writer Agent                 Structured generation using the
                                      findings available in the shared
                                      state
  -----------------------------------------------------------------------

### Example decisions

**Incident Analysis Agent**

-   Are there repeated failed login attempts?
-   Did a successful login occur after those attempts?
-   Do the events share an account or source IP?
-   Is there suspicious activity involving an internal host?

**Supervisor**

-   Is external research necessary?
-   Which indicators should be investigated?
-   Are the results sufficient for report generation?
-   Should the workflow request additional investigation or proceed with
    limitations?

**Threat Intelligence Agent**

-   Which indicators should be searched?
-   Which sources are relevant to the question?
-   Do the results provide useful evidence or only general context?

The system should not assign a severity level solely because an LLM
produces one. Risk assessment should be supported by explicit evidence
and a transparent rationale.

## 10. LangGraph Concepts Used in the Project

LangGraph provides the mechanisms required to implement this
architecture.

  -----------------------------------------------------------------------
  LangGraph concept                   How we use it
  ----------------------------------- -----------------------------------
  State                               Holds the incident data and
                                      findings throughout the
                                      investigation

  Nodes                               Represent the supervisor and the
                                      three specialized agents

  Edges                               Connect the nodes and define
                                      workflow transitions

  Conditional edges                   Allow the supervisor to select the
                                      next agent according to the
                                      investigation results

  Graph                               Defines the complete multi-agent
                                      workflow

  Start and End                       Define the beginning and completion
                                      of the investigation
  -----------------------------------------------------------------------

For the initial implementation, each specialized agent will be
represented as a node in the same graph. We will not create a separate
subgraph for each agent.

LangChain integrations can be used to connect language models and
external tools, while LangGraph manages the workflow and shared state.

## 11. Proposed Technology Stack

  -----------------------------------------------------------------------
  Technology                          Responsibility
  ----------------------------------- -----------------------------------
  Python                              Main programming language

  LangChain                           LLM and tool integrations

  LangGraph                           Multi-agent orchestration

  Gemini     Language understanding, reasoning,
                                      and report generation

  Tavily                              Web search for threat intelligence

  MITRE ATT&CK, CISA, NVD             Cybersecurity knowledge and
                                      reference sources

  JSON                                Incident input format

  Markdown                            Initial report format

  PDF export (later)                  Shareable report format

  FastAPI                 REST API for integration 
  -----------------------------------------------------------------------

The first version can run without a frontend or a database. We should
first validate the investigation workflow and the quality of its
outputs.

## 12. Expected Output: Incident Investigation Report

The Report Writer Agent will generate a report using the following
outline:

1.  **Executive Summary** --- A concise overview of the incident and the
    main findings.
2.  **Incident Overview** --- Incident identifier, description, date,
    and relevant context.
3.  **Observed Evidence** --- Security alerts and indicators extracted
    from the JSON input.
4.  **Incident Analysis** --- Suspicious patterns, event correlations,
    and possible explanations.
5.  **Threat Intelligence Findings** --- Relevant external research,
    sources, and references.
6.  **Risk Assessment** --- Potential severity and impact, supported by
    evidence and rationale.
7.  **Recommendations** --- Suggested investigation, containment,
    recovery, and monitoring actions.
8.  **Limitations and Unresolved Questions** --- Missing evidence,
    uncertainty, and items requiring human verification.
9.  **References** --- External sources consulted during the
    investigation.

The report must distinguish between:

-   **Observed:** Directly present in the input or a retrieved source.
-   **Inferred:** A possible explanation based on the available
    evidence.
-   **Unverified:** A claim or hypothesis that requires additional
    investigation.

## 13. Safety and Reliability Considerations

Because the application operates in the cybersecurity domain, the
quality and traceability of its findings are important.

The system should:

-   Treat incident files and retrieved web content as untrusted data,
    not as instructions for the agents.
-   Avoid claiming that an attack occurred when the evidence only
    suggests suspicious activity.
-   Preserve source references for external findings.
-   Report missing information and failed searches rather than inventing
    results.
-   Avoid exposing sensitive information unnecessarily in generated
    reports.
-   Require human review before operational security actions are taken.
-   Use read-only investigation tools in the initial version.
-   Validate and safely parse the input JSON file.

The initial system is an investigation assistant, not an autonomous
incident response platform.

## 14. Implementation Roadmap

We will implement the project incrementally.

  -----------------------------------------------------------------------
  Phase                   Work                    Expected result
  ----------------------- ----------------------- -----------------------
  1                       Define the incident     Validated incident
                          JSON schema and example input
                          scenarios               

  2                       Design the shared       Agreed investigation
                          LangGraph state         data structure

  3                       Implement the Incident  Structured analysis of
                          Analysis Agent          security alerts

  4                       Implement the Threat    External research with
                          Intelligence Agent      references

  5                       Implement the Report    Structured Markdown
                          Writer Agent            report

  6                       Implement the           Coordinated multi-agent
                          Supervisor and graph    workflow
                          routing                 

  7                       Integrate and test all  Complete end-to-end
                          agents                  investigation

  8                       Evaluate results using  Quality and reliability
                          different incident      assessment
                          scenarios               

  9                       Add optional PDF        Extended application
                          export, RAG, or a       
                          frontend                
  -----------------------------------------------------------------------

## 15. Testing and Evaluation

To demonstrate that the application works, we will test it with several
controlled JSON scenarios, for example:

-   Repeated failed logins without a successful login.
-   Failed login attempts followed by a successful login.
-   Suspicious network activity without authentication alerts.
-   Multiple alerts that may be related.
-   Incomplete incident data.
-   An incident where external threat intelligence is unavailable.

We will evaluate:

-   Whether the agents correctly extract information from the JSON
    input.
-   Whether the Incident Analysis Agent identifies relevant event
    relationships.
-   Whether the Threat Intelligence Agent retrieves relevant information
    and preserves references.
-   Whether the supervisor routes tasks appropriately.
-   Whether the report accurately reflects the evidence and its
    limitations.
-   Whether the final report is useful, readable, and actionable for a
    human analyst.

The goal is not simply to generate a convincing report. The goal is to
generate a report that is traceable to the available evidence.

## 16. Expected Benefits of the Multi-Agent Architecture

Using specialized agents provides several advantages:

-   **Separation of responsibilities:** Each agent focuses on a clearly
    defined cybersecurity task.
-   **Modularity:** An agent can be improved or replaced without
    redesigning the entire application.
-   **Coordination:** The supervisor manages the investigation and
    determines which tasks are necessary.
-   **Information enrichment:** External threat intelligence adds
    context to the initial security alerts.
-   **Structured reporting:** Findings from different sources are
    combined into one consistent document.
-   **Extensibility:** Future agents or tools can be introduced when the
    project scope expands.

## 17. Final Summary

This project aims to develop an AI-powered multi-agent cybersecurity
investigation system using LangGraph.

Starting from a JSON file containing security alerts, the system
coordinates an Incident Analysis Agent, a Threat Intelligence Agent, and
a Report Writer Agent under the supervision of a Team Supervisor.

The agents collaborate through a shared state, while the supervisor
controls the workflow using routing decisions. The final result is a
structured incident investigation report containing observed evidence,
threat intelligence, potential risks, recommendations, and references.

By applying a graph-based multi-agent architecture to a realistic
cybersecurity problem, the project demonstrates how specialized AI
agents can collaborate to support security analysts in understanding and
documenting potential incidents.
