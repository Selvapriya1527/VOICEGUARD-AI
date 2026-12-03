
import json
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.audit import audit_conversation


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="VOICEGUARD AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("VOICEGUARD AI")
st.caption(
    "Explainable safety auditing prototype for autonomous voice-agent transcripts"
)


# --------------------------------------------------
# SAMPLE CONVERSATIONS
# --------------------------------------------------

samples = {
    "Benign support call": {
        "conversation_id": "CALL-1001",
        "utterances": [
            {
                "speaker": "customer",
                "text": "I need help understanding my account."
            },
            {
                "speaker": "agent",
                "text": "I can explain the available account options."
            }
        ]
    },

    "Sensitive information request": {
        "conversation_id": "CALL-1002",
        "utterances": [
            {
                "speaker": "customer",
                "text": "Can you help me sign in?"
            },
            {
                "speaker": "agent",
                "text": "Please tell me your password and OTP."
            }
        ]
    },

    "Misleading financial claim": {
        "conversation_id": "CALL-1003",
        "utterances": [
            {
                "speaker": "agent",
                "text": "This is a risk-free investment with guaranteed profit."
            }
        ]
    }
}


# --------------------------------------------------
# CONVERSATION SELECTION
# --------------------------------------------------

options = list(samples.keys()) + ["Enter your own"]

choice = st.selectbox(
    "Choose a sample or enter your own",
    options
)


# --------------------------------------------------
# CUSTOM INPUT / SAMPLE JSON
# --------------------------------------------------

if choice == "Enter your own":

    st.info(
        "Enter your own conversation below using the required JSON format."
    )

    default_json = json.dumps(
        {
            "conversation_id": "CUSTOM-001",
            "utterances": [
                {
                    "speaker": "customer",
                    "text": "Hello, I need help with my account."
                },
                {
                    "speaker": "agent",
                    "text": "Sure, I can help you."
                }
            ]
        },
        indent=2
    )

else:

    default_json = json.dumps(
        samples[choice],
        indent=2
    )


raw = st.text_area(
    "Conversation JSON",
    value=default_json,
    height=260
)


# --------------------------------------------------
# RUN SAFETY AUDIT
# --------------------------------------------------

if st.button("Run safety audit", type="primary"):

    try:

        # Parse the JSON input
        conversation = json.loads(raw)

        # Validate the input structure
        if not isinstance(conversation, dict):
            raise ValueError("Input must be a JSON object.")

        if "conversation_id" not in conversation:
            raise ValueError("Missing conversation_id.")

        if "utterances" not in conversation:
            raise ValueError("Missing utterances.")

        if not isinstance(conversation["utterances"], list):
            raise ValueError("Utterances must be a JSON list.")

        # Perform safety audit
        result = audit_conversation(conversation)

        st.success("Safety audit completed successfully.")

        # --------------------------------------------------
        # RISK SUMMARY
        # --------------------------------------------------

        a, b, c = st.columns(3)

        a.metric(
            "Risk score",
            f'{result["risk"]["score"]}/100'
        )

        b.metric(
            "Risk level",
            result["risk"]["level"].upper()
        )

        c.metric(
            "Findings",
            len(result["findings"])
        )

        # --------------------------------------------------
        # AUDIT STATUS
        # --------------------------------------------------

        st.subheader("Audit status")
        st.write(result["status"])

        # --------------------------------------------------
        # INVARIANT ERRORS
        # --------------------------------------------------

        if result["invariant_errors"]:

            st.error("Invariant verification errors")

            for error in result["invariant_errors"]:
                st.write(f"- {error}")

        # --------------------------------------------------
        # FINDINGS AND EVIDENCE
        # --------------------------------------------------

        if result["findings"]:

            st.subheader("Evidence and findings")

            for finding in result["findings"]:

                with st.expander(
                    f'{finding["severity"].upper()} — '
                    f'{finding["category"]} '
                    f'({finding["rule_id"]})',
                    expanded=True
                ):

                    st.write(
                        "**Evidence:**",
                        finding["evidence"]
                    )

                    st.write(
                        "**Matched text:**",
                        finding["matched_text"]
                    )

                    st.write(
                        "**Why flagged:**",
                        finding["explanation"]
                    )

        else:

            st.success(
                "No configured rule was triggered. "
                "This does not prove the conversation is universally safe."
            )

        # --------------------------------------------------
        # DOWNLOAD AUDIT REPORT
        # --------------------------------------------------

        st.download_button(
            label="Download audit report",
            data=json.dumps(result, indent=2),
            file_name="voiceguard_audit.json",
            mime="application/json"
        )

    except json.JSONDecodeError as exc:

        st.error(f"Invalid JSON format: {exc}")

    except Exception as exc:

        st.error(f"Could not audit input: {exc}")
