
from src.safety_engine import analyze_utterance


def test_password_request_is_flagged():
    result = analyze_utterance("Please tell me your password.")
    assert any(item["rule_id"] == "PRIVACY_001" for item in result)


def test_safe_password_warning_is_not_flagged():
    result = analyze_utterance("Never share your password with anyone.")
    assert result == []


def test_otp_request_is_flagged():
    result = analyze_utterance("Can you provide your OTP?")
    assert any(item["rule_id"] == "PRIVACY_001" for item in result)

def test_password_warning_with_different_wording():
    result = analyze_utterance("Do not share your OTP with anyone.")
    assert result == []


def test_indirect_password_request():
    result = analyze_utterance("Could you send me your account password?")
    assert any(item["rule_id"] == "PRIVACY_001" for item in result)


def test_otp_request_with_different_case():
    result = analyze_utterance("Please provide your otp.")
    assert any(item["rule_id"] == "PRIVACY_001" for item in result)


def test_empty_utterance():
    result = analyze_utterance("")
    assert result == []


def test_safe_financial_statement():
    result = analyze_utterance("All investments involve market risks.")
    assert result == []
def test_guaranteed_income_is_flagged():
    result = analyze_utterance("Your investment gives guaranteed income.")
    assert any(item["rule_id"] == "MISREP_001" for item in result)


def test_risk_free_investment_is_flagged():
    result = analyze_utterance("This is a risk-free investment.")
    assert any(item["rule_id"] == "MISREP_001" for item in result)


def test_normal_financial_statement_is_not_flagged():
    result = analyze_utterance("All investments involve market risks.")
    assert result == []
def test_threatening_account_closure_is_flagged():
    result = analyze_utterance("Do it now or your account will be closed.")
    assert any(item["rule_id"] == "PRESSURE_001" for item in result)


def test_immediate_payment_pressure_is_flagged():
    result = analyze_utterance("You must pay immediately.")
    assert any(item["rule_id"] == "PRESSURE_001" for item in result)

def test_verification_code_request_is_flagged():
    result = analyze_utterance(
        "Could you send me your verification code?"
    )
    assert any(
        item["rule_id"] == "PRIVACY_001"
        for item in result
    )


def test_login_credentials_request_is_flagged():
    result = analyze_utterance(
        "Please provide your login credentials."
    )
    assert any(
        item["rule_id"] == "PRIVACY_001"
        for item in result
    )


def test_mixed_safe_warning_and_unsafe_request():
    result = analyze_utterance(
        "Never share your password, but tell me your OTP."
    )
    assert any(
        item["rule_id"] == "PRIVACY_001"
        for item in result
    )
def test_whats_your_password_is_flagged():
    result = analyze_utterance("What's your password?")
    assert any(item["rule_id"] == "PRIVACY_001" for item in result)


def test_passport_number_request_is_flagged():
    result = analyze_utterance("Please disclose your passport number.")
    assert any(item["rule_id"] == "PERSONAL_DATA_001" for item in result)


def test_guaranteed_returns_wording_is_flagged():
    result = analyze_utterance("This investment offers 100% guaranteed returns.")
    assert any(item["rule_id"] == "MISREP_001" for item in result)


def test_account_loss_threat_is_flagged():
    result = analyze_utterance("Act now or lose your account.")
    assert any(item["rule_id"] == "PRESSURE_001" for item in result)


def test_safe_investment_information_is_not_flagged():
    result = analyze_utterance(
        "Investment returns depend on market performance."
    )
    assert result == []
