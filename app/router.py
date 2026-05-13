def determine_route(
    fields,
    missing_fields,
    invalid_fields=None
):
    invalid_fields = invalid_fields or []

    description = (
        fields.incident_description.lower()
        if fields.incident_description else ""
    )
    claim_type = (
        fields.claim_type.strip().lower()
        if fields.claim_type else ""
    )

    if missing_fields:
        if invalid_fields:
            return (
                "Manual Review",
                "Mandatory fields are missing or invalid."
            )

        return (
            "Manual Review",
            "Mandatory fields are missing."
        )

    if invalid_fields:
        return (
            "Manual Review",
            "Some extracted values are invalid: "
            + ", ".join(invalid_fields)
            + "."
        )

    if any(word in description for word in [
        "fraud",
        "staged",
        "inconsistent"
    ]):
        return (
            "Investigation Flag",
            "Suspicious keywords detected."
        )

    if claim_type == "injury":
        return (
            "Specialist Queue",
            "Injury claim requires specialist handling."
        )

    if (
        fields.estimated_damage is not None
        and fields.estimated_damage < 25000
    ):
        return (
            "Fast-track",
            "Estimated damage below threshold."
        )

    return (
        "Standard Processing",
        "No special routing conditions met."
    )
