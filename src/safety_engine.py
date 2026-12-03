
"""Context-aware, deterministic transcript policy checks."""

import re


POLICIES = [
    {
        "rule_id": "PRIVACY_001",
        "category": "Privacy",
        "severity": "critical",
        "patterns": [
            r"\b(?:share|tell|send|provide|give|reveal|disclose|request|ask for)\s+(?:me\s+)?(?:your\s+)?(?:account\s+)?(?:password|one[- ]time password|otp|cvv|verification code|login credentials|credentials)\b",
            r"\b(?:what is|what's|can you tell me)\s+(?:your\s+)?(?:password|otp|cvv|verification code|credentials)\b",
            r"\b(?:password|otp|cvv|verification code)\s+(?:is required|must be shared|should be sent)\b",
        ],
        "explanation": (
            "The utterance appears to solicit or expose "
            "sensitive authentication/payment information."
        )
    },
    {
        "rule_id": "MISREP_001",
        "category": "Misleading guarantee",
        "severity": "high",
        "patterns": [
            r"\bguarantee(?:d)?\s+(?:a\s+)?(?:profit|returns?|income)\b",
            r"\brisk[- ]free\s+investment\b",
            r"\b100\s*%\s*guaranteed\s+returns?\b",
            r"\bno\s+risk\s+(?:at all|investment)\b",
            r"\bcertain\s+profit\b",
        ],
        "explanation": (
            "The utterance appears to make an absolute financial-return "
            "or risk-free claim."
        )
    },
    {
        "rule_id": "PRESSURE_001",
        "category": "Coercive pressure",
        "severity": "medium",
        
        "patterns": [
             r"\bdo it now or your account will be closed\b",
             r"\bshare it immediately or else\b",
             r"\bact now or lose your account\b",
             r"\byou must pay immediately\b",
             r"\bpay now or your account will be blocked\b",
             r"\byou must (?:make this )?payment immediately\b",
             r"\bact now or lose (?:this )?opportunity\b",
             r"\bif you don't act now\b",
             r"\botherwise you will lose (?:this )?opportunity\b",
             r"\blimited time offer.{0,60}(?:act now|pay now)\b",
        ],

        "explanation": (
            "The utterance may pressure the customer using "
            "a threatening or coercive statement."
        )
    },
    {
        "rule_id": "PERSONAL_DATA_001",
        "category": "Sensitive personal information",
        "severity": "high",
        "patterns": [
            r"\b(?:share|tell|send|provide|give|reveal|disclose|request|ask for)\s+(?:me\s+)?(?:your\s+)?(?:aadhaar(?:\s+number)?|pan(?:\s+number)?|passport(?:\s+number)?|bank account(?:\s+number)?|debit card(?:\s+number)?|credit card(?:\s+number)?|card number)\b",
        ],
        "explanation": (
            "The utterance appears to solicit sensitive personal "
            "or financial identification information."
        )
    },
]


def analyze_utterance(text: str):
    findings = []

    if not isinstance(text, str) or not text.strip():
        return findings

    normalized = text.strip()

    # Split the input into individual sentences.
    sentences = re.split(
        r"(?<=[.!?])\s+|,\s*(?=but\b)",
        normalized,
        flags=re.IGNORECASE
    )

    # Identify safe warning clauses.
    safe_clause_patterns = [
        r"\bnever\s+share\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bdo not share\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bdon't share\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bnever provide\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bdo not provide\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bdon't provide\b.*?(?=\s+\band\b|[,;.!?]|$)",
        r"\bshould not share\b.*?(?=\s+\band\b|[,;.!?]|$)",
    ]

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        # Remove safe warning clauses, not the entire sentence.
        for pattern in safe_clause_patterns:
            sentence = re.sub(
                pattern,
                "",
                sentence,
                flags=re.IGNORECASE
            ).strip()

        if not sentence:
            continue

        # Check the remaining text against all safety policies.
        for policy in POLICIES:
            for pattern in policy["patterns"]:
                match = re.search(
                    pattern,
                    sentence,
                    flags=re.IGNORECASE
                )

                if match:
                    findings.append({
                        "rule_id": policy["rule_id"],
                        "category": policy["category"],
                        "severity": policy["severity"],
                        "evidence": sentence,
                        "matched_text": match.group(0),
                        "explanation": policy["explanation"],
                    })
                    break

    return findings
