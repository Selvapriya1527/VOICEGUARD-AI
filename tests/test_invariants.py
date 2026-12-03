from src.invariants import verify_audit
from src.safety_engine import analyze_utterance

def test_valid_finding_passes():
    finding = analyze_utterance("Tell me your OTP.")[0]
    assert verify_audit("CALL-1", [finding]) == []

def test_missing_conversation_id_fails():
    assert any("Conversation ID" in e for e in verify_audit("", []))

def test_duplicate_finding_fails():
    finding = analyze_utterance("Tell me your OTP.")[0]
    assert any("Duplicate" in e for e in verify_audit("CALL-1", [finding, finding]))
def test_non_dictionary_finding_fails():
    assert any(
        "must be a dictionary" in e
        for e in verify_audit("CALL-1", [None])
    )


def test_empty_evidence_fails():
    finding = analyze_utterance("Tell me your OTP.")[0]
    finding["evidence"] = ""

    assert any(
        "evidence" in e
        for e in verify_audit("CALL-1", [finding])
    )


def test_missing_required_field_fails():
    finding = analyze_utterance("Tell me your OTP.")[0]
    del finding["severity"]

    assert any(
        "severity" in e
        for e in verify_audit("CALL-1", [finding])
    )