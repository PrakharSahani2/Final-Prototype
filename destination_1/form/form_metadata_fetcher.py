import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from form.form_metadata_model import FormMetadata, FormField


def fetch_form_metadata(website_url: str) -> FormMetadata:
    """
    Fetch form metadata directly from website HTML.
    """

    response = requests.get(website_url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    form = soup.find("form")
    if not form:
        raise RuntimeError("No <form> tag found on the page")

    # 🔴 Resolve submit URL
    action = form.get("action") or website_url
    action_url = urljoin(website_url, action)

    fields = []

    # 🔹 INPUT fields
    for inp in form.find_all("input"):
        field_type = inp.get("type", "text").lower()
        name = inp.get("name") or inp.get("id")

        if not name:
            continue
        if field_type in ("submit", "button", "hidden"):
            continue

        # Radio / checkbox options handled separately
        if field_type in ("radio", "checkbox"):
            continue

        fields.append(
            FormField(
                field_id=name,
                label=name,
                field_type=field_type,
                options=None,
            )
        )

    # 🔹 RADIO & CHECKBOX groups
    radio_groups = {}
    checkbox_groups = {}

    for inp in form.find_all("input"):
        field_type = inp.get("type", "").lower()
        name = inp.get("name")

        if field_type == "radio" and name:
            radio_groups.setdefault(name, []).append(inp.get("value", ""))

        if field_type == "checkbox" and name:
            checkbox_groups.setdefault(name, []).append(inp.get("value", ""))

    for name, options in radio_groups.items():
        fields.append(
            FormField(
                field_id=name,
                label=name,
                field_type="radio",
                options=options,
            )
        )

    for name, options in checkbox_groups.items():
        fields.append(
            FormField(
                field_id=name,
                label=name,
                field_type="checkbox",
                options=options,
            )
        )

    # 🔹 SELECT (dropdown)
    for select in form.find_all("select"):
        name = select.get("name") or select.get("id")
        if not name:
            continue

        options = [
            opt.text.strip()
            for opt in select.find_all("option")
            if opt.text
        ]

        fields.append(
            FormField(
                field_id=name,
                label=name,
                field_type="dropdown",
                options=options,
            )
        )

    return FormMetadata(
        form_id=action_url,   # ← this is the submit URL
        fields=fields,
    )
