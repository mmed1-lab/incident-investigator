import json

from config.settings import get_llm
from agents.incident_analysis.agent import create_incident_analysis_agent


def main():

    # 1. Load the incident data
    with open(
        "data/incidents/sample_incident.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_data = json.load(file)

    # 2. Initialize the LLM
    llm = get_llm()

    # 3. Create Agent 1
    agent = create_incident_analysis_agent(llm)

    # 4. Prepare the initial state
    initial_state = {
        "incident_data": incident_data
    }

    # 5. Execute Agent 1
    result = agent(initial_state)

    # 6. Save Agent 1's analysis into a JSON file
    with open(
        "tests/fixtures/incident_analysis.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            result["incident_analysis"],
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Incident analysis saved successfully!")

    # 7. Display the result
    print(json.dumps(
        result["incident_analysis"],
        indent=4,
        ensure_ascii=False
    ))


if __name__ == "__main__":
    main()