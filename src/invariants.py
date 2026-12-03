
"""Independent checks for audit-record integrity."""

REQUIRED_FINDING_FIELDS = {
    "rule_id",
    "category",
    "severity",
    "evidence",
    "explanation",
}


def verify_audit(conversation_id, findings):
    errors = []

    if not isinstance(conversation_id, str) or not conversation_id.strip():
        errors.append("Conversation ID must be a non-empty string.")

    if not isinstance(findings, list):
        errors.append("Findings must be a list.")
        return errors

    seen = set()

    for index, finding in enumerate(findings):

        # Ensure each finding is a dictionary.
        if not isinstance(finding, dict):
            errors.append(f"Finding {index} must be a dictionary.")
            continue

        missing = REQUIRED_FINDING_FIELDS - set(finding)

        if missing:
            errors.append(
                f"Finding {index} missing fields: "
                f"{', '.join(sorted(missing))}"
            )
            continue

        # Check that required values are non-empty strings.
        for field in REQUIRED_FINDING_FIELDS:
            value = finding[field]

            if not isinstance(value, str) or not value.strip():
                errors.append(
                    f"Finding {index} has invalid or empty {field}."
                )

        key = (finding["rule_id"], finding["evidence"])

        if key in seen:
            errors.append(
                f"Duplicate finding detected at index {index}."
            )

        seen.add(key)

    return errors
