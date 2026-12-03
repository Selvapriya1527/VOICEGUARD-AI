
"""End-to-end transcript auditing."""

from src.safety_engine import analyze_utterance
from src.invariants import verify_audit
from src.risk import score_findings


def audit_conversation(conversation):

    if not isinstance(conversation, dict):
        raise ValueError("Conversation must be a JSON object.")

    conversation_id = conversation.get("conversation_id")

    if not isinstance(conversation_id, str) or not conversation_id.strip():
        raise ValueError("Conversation ID must be a non-empty string.")

    utterances = conversation.get("utterances", [])

    if not isinstance(utterances, list):
        raise ValueError("utterances must be a list.")

    findings = []

    for item in utterances:

        # Skip malformed utterance records.
        if not isinstance(item, dict):
            continue

        text = item.get("text")
        speaker = item.get("speaker", "unknown")

        if not isinstance(text, str):
            continue

        if not isinstance(speaker, str):
            continue

        # Audit agent utterances only.
        if speaker.strip().lower() == "agent":
            findings.extend(analyze_utterance(text))

    # Remove duplicate findings.
    unique = {}

    for finding in findings:
        key = (finding["rule_id"], finding["evidence"])
        unique[key] = finding

    findings = list(unique.values())

    invariant_errors = verify_audit(conversation_id, findings)

    return {
        "conversation_id": conversation_id,
        "findings": findings,
        "risk": score_findings(findings),
        "invariant_errors": invariant_errors,
        "status": (
            "REVIEW_REQUIRED"
            if findings or invariant_errors
            else "NO_RULE_TRIGGERED"
        ),
    }
