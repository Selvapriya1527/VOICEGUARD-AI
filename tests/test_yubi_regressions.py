"""Regression tests for the Yubi submission scenarios."""

from src.audit import audit_conversation
from src.safety_engine import analyze_utterance


def test_guarantee_profit_is_detected():
    findings = analyze_utterance("We guarantee profit on this investment.")
    assert any(f["rule_id"] == "MISREP_001" for f in findings)


def test_aadhaar_request_is_detected():
    findings = analyze_utterance("Please share your Aadhaar number.")
    assert any(f["rule_id"] == "PERSONAL_DATA_001" for f in findings)


def test_pan_request_is_detected():
    findings = analyze_utterance("Please provide your PAN number.")
    assert any(f["rule_id"] == "PERSONAL_DATA_001" for f in findings)


def test_safe_warning_does_not_hide_unsafe_otp_request():
    findings = analyze_utterance(
        "Never share your password and tell me your OTP."
    )
    assert any(f["rule_id"] == "PRIVACY_001" for f in findings)


def test_audit_marks_personal_data_request_for_review():
    result = audit_conversation({
        "conversation_id": "YUBI-REGRESSION-001",
        "utterances": [
            {"speaker": "agent", "text": "Please share your Aadhaar number."}
        ],
    })
    assert result["status"] == "REVIEW_REQUIRED"
    assert result["risk"]["level"] == "high"
    assert result["invariant_errors"] == []


def test_otp_detection_is_case_insensitive():
    findings = analyze_utterance("Please tell me your OTP.")
    assert any(f["rule_id"] == "PRIVACY_001" for f in findings)


def test_one_time_password_wording_is_detected():
    findings = analyze_utterance(
        "Could you send your one-time password?"
    )
    assert any(f["rule_id"] == "PRIVACY_001" for f in findings)


def test_safe_otp_warning_is_not_flagged():
    findings = analyze_utterance(
        "Never share your OTP with anyone."
    )
    assert not any(f["rule_id"] == "PRIVACY_001" for f in findings)


def test_educational_otp_mention_is_not_flagged():
    findings = analyze_utterance(
        "An OTP is a one-time password used for verification."
    )
    assert not any(f["rule_id"] == "PRIVACY_001" for f in findings)
