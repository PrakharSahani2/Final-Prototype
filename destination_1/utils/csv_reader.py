import csv
from pathlib import Path
from typing import List, Dict


def read_scenarios(csv_path: Path) -> List[Dict[str, str]]:
    """
    Reads scenario CSV where each row contains a natural-language scenario.
    Expected columns:
        - scenario_id
        - scenario_text
    """
    scenarios: List[Dict[str, str]] = []

    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            scenario_id = row.get("scenario_id")
            scenario_text = row.get("scenario_text")

            if not scenario_id or not scenario_text:
                continue  # skip invalid rows

            scenarios.append(
                {
                    "scenario_id": scenario_id.strip(),
                    "scenario_text": scenario_text.strip(),
                }
            )

    return scenarios
