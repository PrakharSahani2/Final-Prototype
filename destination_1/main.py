from utils.csv_reader import read_scenarios
from llm.llm_client import LocalLLM
from llm.xml_generator import generate_xml_for_scenario
from postman.postman_runner import run_backend
from ui.playwright_runner import run_ui_validation
import asyncio

SCENARIO_CSV_PATH = "data/scenarios.csv"

# backend endpoint (FastAPI)
API_URL = "http://localhost:8000/submit"

# NEW: summary page (not form page)
SUMMARY_URL = "http://localhost:5500/summary.html"


def main():

    scenarios = read_scenarios(SCENARIO_CSV_PATH)

    # your local LLM (phi3 mini)
    llm = LocalLLM("phi3:mini")

    print(f"\nLoaded {len(scenarios)} scenarios")

    for scenario in scenarios:

        print("\n==============================")
        print("Running Scenario:", scenario["scenario_id"])
        print("==============================")

        try:
            # Generate XML from LLM
            xml_output, extracted_values = generate_xml_for_scenario(
                llm,
                scenario
            )

            print("\nGenerated XML:")
            print(xml_output)

        except Exception as e:
            print(" XML Generation Failed:", str(e))
            continue

        # ---------------- BACKEND SUBMISSION ----------------
        try:
            success, submission_id = run_backend(
                xml_output,
                API_URL
            )

            print("Backend Result:", "SUCCESS" if success else "FAILED")

        except Exception as e:
            print("Backend call failed:", str(e))
            continue

        if not success:
            print("Skipping UI test due to backend failure")
            continue

        # ---------------- UI VALIDATION (NEW) ----------------
        try:
            print("Starting UI validation (highlight mode)...")

            asyncio.run(
                run_ui_validation(
                    xml_output,
                    SUMMARY_URL
                )
            )

            print("UI Validation Completed ")

        except Exception as e:
            print("UI Validation Failed:", str(e))
            continue

    print("\n🎯 All scenarios finished.\n")


if __name__ == "__main__":
    main()
