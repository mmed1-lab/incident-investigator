import json

from config.settings import get_llm

from agents.threat_intelligence.agent import (
    create_threat_intelligence_agent
)


def main():

    with open(
        "data/incidents/sample_incident.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_data = json.load(file)

    with open(
        "tests/fixtures/incident_analysis.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_analysis = json.load(file)

    llm = get_llm()

    agent = create_threat_intelligence_agent(llm)

    initial_state = {
        "incident_data": incident_data,
        "incident_analysis": incident_analysis
    }

    result = agent(initial_state)

    print(json.dumps(
        result["threat_intelligence"],
        indent=4,
        ensure_ascii=False
    ))


if __name__ == "__main__":
    main()