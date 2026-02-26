import requests
import xml.etree.ElementTree as ET
import json
import re

def run_backend(xml_string, api_url):

    #Parse XML
    try:
        root = ET.fromstring(xml_string)
    except Exception as e:
        print("Invalid XML:", e)
        return False, None

    payload = {}

    # Extract step → field values
    for step in root.findall("step"):
        for field in step.findall("field"):

            field_id = field.attrib.get("id")
            field_type = field.attrib.get("type")

            value_node = field.find("value")
            raw = value_node.text if value_node is not None else None

            #GLOBAL FALLBACK for missing values
            if raw is None or raw == "":
                if field_type == "int":
                    raw = "0"
                elif field_type == "float":
                    raw = "0.0"
                elif field_type == "list":
                    raw = "[]"
                else:
                    raw = "NA"

            try:
                #INTEGER HANDLING (safe for pincode etc.)
                if field_type == "int":

                    clean_value = re.sub(r"[^\d]", "", str(raw))

                    if clean_value == "":
                        clean_value = "0"

                    payload[field_id] = int(clean_value)

                #FLOAT HANDLING (salary parsing)
                elif field_type == "float":

                    text = str(raw).lower().strip()

                    #extract numeric part
                    numbers = re.findall(r"\d+\.?\d*", text)

                    if not numbers:
                        value = 0.0
                    else:
                        value = float(numbers[0])

                    #detect units
                    if "crore" in text:
                        value = value * 100
                    #lakh / lpa stays same numeric value

                    payload[field_id] = value

                #LIST (checkbox)
                elif field_type == "list":
                    try:
                        payload[field_id] = json.loads(raw)
                    except Exception:
                        payload[field_id] = []

                #TEXT
                else:
                    payload[field_id] = str(raw).strip()

            except Exception as e:
                print(f"Conversion failed for {field_id} with value: {raw}")
                print("Error:", str(e))
                payload[field_id] = None   # fallback instead of failing entire run

    print("\nBackend Payload:")
    print(payload)

    #Send request to backend
    try:
        response = requests.post(api_url, json=payload)
    except Exception as e:
        print("Backend connection failed:", e)
        return False, None

    print("Response Status:", response.status_code)
    print("Response Body:", response.text)

    if response.status_code != 200:
        return False, None

    #Parse backend response
    try:
        result = response.json()
        submission_id = result.get("submission_id", "NO_ID")
    except Exception:
        print("Invalid backend JSON")
        return False, None

    return True, submission_id
