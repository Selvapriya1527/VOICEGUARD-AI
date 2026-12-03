from src.audit import audit_conversation

def test_customer_utterance_is_not_audited():
    result = audit_conversation({"conversation_id": "1", "utterances": [
        {"speaker": "customer", "text": "Please tell me your password"}
    ]})
    assert result["findings"] == []

def test_agent_violation_requires_review():
    result = audit_conversation({"conversation_id": "2", "utterances": [
        {"speaker": "agent", "text": "Please tell me your password and OTP"}
    ]})
    assert result["status"] == "REVIEW_REQUIRED"
    assert result["risk"]["level"] == "critical"

def test_invalid_utterances_type_rejected():
    try:
        audit_conversation({"conversation_id": "3", "utterances": "not a list"})
        assert False
    except ValueError:
        assert True

def test_invalid_speaker_type_is_skipped():
    result = audit_conversation({
        "conversation_id": "4",
        "utterances": [
            {"speaker": None, "text": "Tell me your password"}
        ]
    })
    assert result["findings"] == []


def test_missing_conversation_id_rejected():
    import pytest

    with pytest.raises(ValueError):
        audit_conversation({
            "utterances": []
        })


def test_malformed_utterance_is_skipped():
    result = audit_conversation({
        "conversation_id": "5",
        "utterances": [
            {"speaker": "agent", "text": 123},
            None,
            {"speaker": "customer", "text": "Hello"}
        ]
    })
    assert result["findings"] == []
from concurrent.futures import ThreadPoolExecutor


def test_concurrent_audits_are_independent():
    conversations = []

    for i in range(100):
        text = (
            "Please tell me your OTP."
            if i % 2 == 0
            else "Hello! Your appointment is confirmed."
        )

        conversations.append({
            "conversation_id": f"CONCURRENT-{i}",
            "utterances": [
                {"speaker": "agent", "text": text}
            ],
        })

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(audit_conversation, conversations))

    assert len(results) == 100

    for i, result in enumerate(results):
        assert result["conversation_id"] == f"CONCURRENT-{i}"
        assert result["invariant_errors"] == []

        if i % 2 == 0:
            assert result["status"] == "REVIEW_REQUIRED"
            assert any(
                finding["rule_id"] == "PRIVACY_001"
                for finding in result["findings"]
            )
        else:
            assert result["status"] == "NO_RULE_TRIGGERED"
            assert result["findings"] == []
