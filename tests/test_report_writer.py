import json

from config.settings import get_llm

from agents.report_writer.agent import (
    create_report_writer_agent
)


def main():

    # 1. Load original incident data
    with open(
        "data/incidents/sample_incident.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_data = json.load(file)

    # 2. Load Agent 1 output
    with open(
        "tests/fixtures/incident_analysis.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_analysis = json.load(file)

    # 3. Load Agent 2 output
    with open(
        "tests/fixtures/threat_intelligence.json",
        "r",
        encoding="utf-8"
    ) as file:
        threat_intelligence = json.load(file)

    # 4. Initialize LLM
    llm = get_llm()

    # 5. Create Agent 3
    agent = create_report_writer_agent(llm)

    # 6. Prepare shared state
    initial_state = {
        "incident_data": incident_data,
        "incident_analysis": incident_analysis,
        "threat_intelligence": threat_intelligence
    }

    # 7. Execute Agent 3
    result = agent(initial_state)

    # 8. Save the generated report as Markdown
    with open(
        "data/reports/incident_report.md",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(result["report"])

    # 9. Display the report
    print("\n===== INCIDENT INVESTIGATION REPORT =====\n")
    print(result["report"])

    print("\nReport saved to data/reports/incident_report.md")


if __name__ == "__main__":
    main()