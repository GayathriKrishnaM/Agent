import re
from datetime import datetime


MANDATORY_FIELDS = [
    "policy_number",
    "policyholder_name",
    "incident_date",
    "incident_location",
    "incident_description",
    "claim_type",
    "estimated_damage",
    "attachments",
    "initial_estimate"
]

STRING_FIELDS = [
    "policy_number",
    "policyholder_name",
    "effective_dates",
    "incident_date",
    "incident_time",
    "incident_location",
    "incident_description",
    "claimant",
    "third_parties",
    "contact_details",
    "asset_type",
    "asset_id",
    "claim_type",
    "attachments"
]

EMPTY_MARKERS = {
    "",
    "n/a",
    "na",
    "null",
    "not provided"
}

DATE_FORMATS = [
    "%m/%d/%Y",
    "%m-%d-%Y",
    "%Y-%m-%d",
    "%d/%m/%Y"
]

TIME_FORMATS = [
    "%I:%M %p",
    "%H:%M",
    "%I %p"
]


def normalize_text(value):

    if value is None:
        return None

    cleaned = value.strip()

    if cleaned.lower() in EMPTY_MARKERS:
        return None

    return cleaned


def is_valid_date(value):

    for date_format in DATE_FORMATS:
        try:
            datetime.strptime(value, date_format)
            return True
        except ValueError:
            continue

    return False


def is_valid_date_range(value):

    parts = re.split(
        r"\s+-\s+|\s+to\s+",
        value,
        maxsplit=1,
        flags=re.I
    )

    if len(parts) != 2:
        return False

    start_date = parts[0].strip()
    end_date = parts[1].strip()

    return (
        is_valid_date(start_date)
        and is_valid_date(end_date)
    )


def is_valid_time(value):

    time_value = value.upper()

    for time_format in TIME_FORMATS:
        try:
            datetime.strptime(time_value, time_format)
            return True
        except ValueError:
            continue

    return False


def normalize_fields(fields):

    invalid_fields = []

    for field_name in STRING_FIELDS:
        value = getattr(fields, field_name)
        normalized = normalize_text(value)
        setattr(fields, field_name, normalized)

    if fields.incident_date and not is_valid_date(
        fields.incident_date
    ):
        fields.incident_date = None
        invalid_fields.append("incident_date")

    if fields.effective_dates and not is_valid_date_range(
        fields.effective_dates
    ):
        fields.effective_dates = None
        invalid_fields.append("effective_dates")

    if fields.incident_time and not is_valid_time(
        fields.incident_time
    ):
        fields.incident_time = None
        invalid_fields.append("incident_time")

    if fields.claim_type and not re.fullmatch(
        r"[A-Za-z][A-Za-z /-]*",
        fields.claim_type
    ):
        fields.claim_type = None
        invalid_fields.append("claim_type")

    if (
        fields.estimated_damage is not None
        and fields.estimated_damage < 0
    ):
        fields.estimated_damage = None
        invalid_fields.append("estimated_damage")

    if (
        fields.initial_estimate is not None
        and fields.initial_estimate < 0
    ):
        fields.initial_estimate = None
        invalid_fields.append("initial_estimate")

    return sorted(set(invalid_fields))


def validate_fields(fields):
    invalid_fields = normalize_fields(fields)

    missing = []

    for field in MANDATORY_FIELDS:

        value = getattr(fields, field)

        if value is None:
            missing.append(field)

    return missing, invalid_fields
