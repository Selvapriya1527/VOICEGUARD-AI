
from src.risk import score_findings


def test_empty_findings():
    result = score_findings([])
    assert result == {"score": 0, "level": "low"}


def test_low_severity():
    result = score_findings([
        {"severity": "low"}
    ])
    assert result == {"score": 10, "level": "low"}


def test_medium_severity():
    result = score_findings([
        {"severity": "medium"}
    ])
    assert result == {"score": 30, "level": "medium"}


def test_high_severity():
    result = score_findings([
        {"severity": "high"}
    ])
    assert result == {"score": 60, "level": "high"}


def test_critical_severity():
    result = score_findings([
        {"severity": "critical"}
    ])
    assert result == {"score": 90, "level": "critical"}


def test_multiple_high_findings():
    result = score_findings([
        {"severity": "high"},
        {"severity": "high"}
    ])
    assert result == {"score": 70, "level": "high"}


def test_risk_score_capped_at_100():
    result = score_findings([
        {"severity": "critical"},
        {"severity": "critical"}
    ])
    assert result == {"score": 100, "level": "critical"}
