
import json

from config.settings import get_llm

from agents.threat_intelligence.agent import (
    create_threat_intelligence_agent
)


def main():

    # 1. Load incident data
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

    # 3. Initialize LLM
    llm = get_llm()

    # 4. Create Agent 2
    agent = create_threat_intelligence_agent(llm)

    # 5. Prepare initial state
    initial_state = {
        "incident_data": incident_data,
        "incident_analysis": incident_analysis
    }

    # 6. Execute Agent 2
    result = agent(initial_state)

    # 7. Save Agent 2 output into JSON fixture
    with open(
        "tests/fixtures/threat_intelligence.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            result["threat_intelligence"],
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Threat intelligence saved successfully!")

    # 8. Display the result
    print(json.dumps(
        result["threat_intelligence"],
        indent=4,
        ensure_ascii=False
    ))


if __name__ == "__main__":
    main()
