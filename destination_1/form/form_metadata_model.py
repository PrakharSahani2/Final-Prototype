from typing import List, Optional


class FormField:
    """
    Represents a single form field in a platform-agnostic way.
    """

    def __init__(
        self,
        field_id: str,
        label: str,
        field_type: str,
        required: bool = False,
        options: Optional[List[str]] = None,
    ):
        self.field_id = field_id
        self.label = label
        self.field_type = field_type
        self.required = required
        self.options = options or []

    def __repr__(self) -> str:
        return (
            f"FormField("
            f"id={self.field_id}, "
            f"label={self.label}, "
            f"type={self.field_type}, "
            f"required={self.required}, "
            f"options={self.options}"
            f")"
        )


class FormMetadata:
    """
    Represents the full form structure.
    """

    def __init__(self, form_id: str, fields: List[FormField]):
        self.form_id = form_id
        self.fields = fields

    def get_field_by_label(self, label: str) -> Optional[FormField]:
        for field in self.fields:
            if field.label.lower() == label.lower():
                return field
        return None

    def __repr__(self) -> str:
        return f"FormMetadata(form_id={self.form_id}, fields={self.fields})"
