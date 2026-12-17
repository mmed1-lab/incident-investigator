
import json
import os

from config.settings import get_llm
from agents.supervisor.supervisor import create_supervisor


def main():

    # 1. Load original incident data
    with open(
        "data/incidents/sample_incident.json",
        "r",
        encoding="utf-8"
    ) as file:
        incident_data = json.load(file)

    # 2. Initialize LLM
    llm = get_llm()

    # 3. Create the supervisor workflow
    supervisor = create_supervisor(llm)

    # 4. Prepare initial state
    initial_state = {
        "incident_data": incident_data
    }

    # 5. Execute the complete workflow
    result = supervisor.invoke(initial_state)

    # 6. Create reports directory if necessary
    os.makedirs("data/reports", exist_ok=True)

    # 7. Save final report
    with open(
        "data/reports/incident_report.md",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(result["report"])

    # 8. Display results
    print("\n===== INVESTIGATION COMPLETED =====")

    print("\n===== INCIDENT ANALYSIS =====")
    print(json.dumps(
        result["incident_analysis"],
        indent=4,
        ensure_ascii=False
    ))

    print("\n===== THREAT INTELLIGENCE =====")
    print(json.dumps(
        result["threat_intelligence"],
        indent=4,
        ensure_ascii=False
    ))

    print("\n===== FINAL REPORT =====")
    print(result["report"])

    print("\nReport saved to data/reports/incident_report.md")


if __name__ == "__main__":
    main()
