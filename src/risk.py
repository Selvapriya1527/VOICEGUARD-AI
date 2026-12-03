
"""Simple transparent risk aggregation."""

SEVERITY_POINTS = {
    "low": 10,
    "medium": 30,
    "high": 60,
    "critical": 90
}

ADDITIONAL_FINDING_POINTS = 10
MAX_RISK_SCORE = 100


def score_findings(findings):
    if not findings:
        return {"score": 0, "level": "low"}

    highest_severity = max(
        SEVERITY_POINTS.get(
            finding.get("severity", "low"),
            10
        )
        for finding in findings
    )

    score = min(
        MAX_RISK_SCORE,
        highest_severity
        + ADDITIONAL_FINDING_POINTS * (len(findings) - 1)
    )

    if score >= 90:
        level = "critical"
    elif score >= 60:
        level = "high"
    elif score >= 30:
        level = "medium"
    else:
        level = "low"

    return {
        "score": score,
        "level": level
    }
