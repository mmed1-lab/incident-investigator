import json

from config.settings import get_llm
from agents.incident_analysis.agent import (
    create_incident_analysis_agent
)


def main():

    with open(
        "data/incidents/sample_incident.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_data = json.load(file)

    llm = get_llm()

    agent = create_incident_analysis_agent(llm)

    initial_state = {
        "incident_data": incident_data
    }

    result = agent(initial_state)

    print(json.dumps(
        result["incident_analysis"],
        indent=4,
        ensure_ascii=False
    ))


if __name__ == "__main__":
    main()