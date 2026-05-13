import re
from app.models import ExtractedFields


LABELS = [
    "Policy Number",
    "Policyholder Name",
    "Effective Dates",
    "Incident Date",
    "Incident Time",
    "Location",
    "Description",
    "Claimant",
    "Third Parties",
    "Contact Details",
    "Asset Type",
    "Asset ID",
    "Estimated Damage",
    "Claim Type",
    "Attachments",
    "Initial Estimate"
]


def search_field(label, text):

    pattern = rf"(?:^|\n)\s*{re.escape(label)}[:\s]+(.*?)(?=\n|$)"

    match = re.search(pattern, text, re.I)

    if not match:
        return None

    value = match.group(1).strip()

    # Prevent accidental capture of next labels
    for next_label in LABELS:
        if value.lower().startswith(next_label.lower()):
            return None

    return value if value else None


def extract_money(value):

    if not value:
        return None

    match = re.search(
        r"-?\d[\d,]*(?:\.\d+)?",
        value
    )

    if not match:
        return None

    value = match.group(0).replace(",", "")

    try:
        return float(value)
    except ValueError:
        return None


def extract_fields(text):

    estimated_damage = search_field(
        "Estimated Damage",
        text
    )

    initial_estimate = search_field(
        "Initial Estimate",
        text
    )

    fields = ExtractedFields(

        policy_number=search_field(
            "Policy Number",
            text
        ),

        policyholder_name=search_field(
            "Policyholder Name",
            text
        ),

        effective_dates=search_field(
            "Effective Dates",
            text
        ),

        incident_date=search_field(
            "Incident Date",
            text
        ),

        incident_time=search_field(
            "Incident Time",
            text
        ),

        incident_location=search_field(
            "Location",
            text
        ),

        incident_description=search_field(
            "Description",
            text
        ),

        claimant=search_field(
            "Claimant",
            text
        ),

        third_parties=search_field(
            "Third Parties",
            text
        ),

        contact_details=search_field(
            "Contact Details",
            text
        ),

        asset_type=search_field(
            "Asset Type",
            text
        ),

        asset_id=search_field(
            "Asset ID",
            text
        ),

        estimated_damage=extract_money(
            estimated_damage
        ),

        claim_type=search_field(
            "Claim Type",
            text
        ),

        attachments=search_field(
            "Attachments",
            text
        ),

        initial_estimate=extract_money(
            initial_estimate
        )
    )

    return fields
