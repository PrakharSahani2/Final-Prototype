import json
import xml.etree.ElementTree as ET
from utils.random_value_generator import generate_random_value


REQUIRED_FIELDS = [
    "name", "email", "phone", "age", "dob", "nationality", "marital_status",
    "address", "city", "state", "pincode", "country", "linkedin", "portfolio",
    "gender", "position", "experience_years", "annual_income",
    "highest_qualification", "notice_period", "current_company", "skills"
]


STEP_MAPPING = {
    "step_1_personal": [
        "name", "email", "phone", "age", "dob", "nationality", "marital_status"
    ],
    "step_2_address": [
        "address", "city", "state", "pincode", "country", "linkedin", "portfolio"
    ],
    "step_3_professional": [
        "gender", "position", "experience_years", "annual_income",
        "highest_qualification", "notice_period", "current_company", "skills"
    ]
}


def get_field_type(field_id):
    if field_id in ["age", "experience_years", "notice_period", "pincode"]:
        return "int"
    elif field_id == "annual_income":
        return "float"
    elif field_id == "skills":
        return "list"
    else:
        return "text"


def generate_xml_for_scenario(llm, scenario):

    prompt = f"""
Extract explicitly mentioned fields from this scenario.

Return ONLY JSON with keys exactly matching form fields.

Fields:
{REQUIRED_FIELDS}

Scenario:
{scenario['scenario_text']}
"""

    llm_response = llm.generate(prompt)

    try:
        extracted_values = json.loads(llm_response)
    except:
        extracted_values = {}

    root = ET.Element("testcase", scenario_id=scenario["scenario_id"])

    # Create steps
    for step_name, fields in STEP_MAPPING.items():

        step_element = ET.SubElement(root, "step", name=step_name)

        for field_id in fields:

            field_type = get_field_type(field_id)

            # TAKE VALUE FROM LLM OR GENERATE
            value = extracted_values.get(field_id)

            # CRITICAL FIX: handle None / empty / invalid
            if value is None or value == "" or str(value).lower() == "none":
                value = generate_random_value(field_type, field_id)
                source = "random"
                verify = "False"
            else:
                source = "scenario"
                verify = "True"

            # Ensure correct formats
            if field_id == "dob":
                # ensure YYYY-MM-DD
                if not isinstance(value, str) or "-" not in value:
                    value = generate_random_value("text", "dob")

            if field_type == "list":
                if not isinstance(value, list):
                    value = [value]
                value_text = json.dumps(value)

            else:
                value_text = str(value)

            field_el = ET.SubElement(
                step_element,
                "field",
                id=field_id,
                type=field_type,
                source=source,
                verify=verify
            )

            val = ET.SubElement(field_el, "value")
            val.text = value_text

    xml_string = ET.tostring(root, encoding="unicode")
    return xml_string, extracted_values
