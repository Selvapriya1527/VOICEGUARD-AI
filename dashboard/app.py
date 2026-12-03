import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
from src.audit import audit_conversation

st.set_page_config(page_title="VOICEGUARD AI", page_icon="🛡️", layout="wide")
st.title("VOICEGUARD AI")
st.caption("Explainable safety auditing prototype for autonomous voice-agent transcripts")

samples = {
    "Benign support call": {
        "conversation_id": "CALL-1001",
        "utterances": [
            {"speaker": "customer", "text": "I need help understanding my account."},
            {"speaker": "agent", "text": "I can explain the available account options."}
        ]
    },
    "Sensitive information request": {
        "conversation_id": "CALL-1002",
        "utterances": [
            {"speaker": "customer", "text": "Can you help me sign in?"},
            {"speaker": "agent", "text": "Please tell me your password and OTP."}
        ]
    },
    "Misleading financial claim": {
        "conversation_id": "CALL-1003",
        "utterances": [
            {"speaker": "agent", "text": "This is a risk-free investment with guaranteed profit."}
        ]
    }
}
choice = st.selectbox("Choose a sample or enter your own", list(samples))
default_json = json.dumps(samples[choice], indent=2)
raw = st.text_area("Conversation JSON", value=default_json, height=260)
if st.button("Run safety audit", type="primary"):
    try:
        result = audit_conversation(json.loads(raw))
        a, b, c = st.columns(3)
        a.metric("Risk score", f'{result["risk"]["score"]}/100')
        b.metric("Risk level", result["risk"]["level"].upper())
        c.metric("Findings", len(result["findings"]))
        st.subheader("Audit status")
        st.write(result["status"])
        if result["invariant_errors"]:
            st.error("\n".join(result["invariant_errors"]))
        if result["findings"]:
            st.subheader("Evidence and findings")
            for f in result["findings"]:
                with st.expander(f'{f["severity"].upper()} — {f["category"]} ({f["rule_id"]})', expanded=True):
                    st.write("**Evidence:**", f["evidence"])
                    st.write("**Matched text:**", f["matched_text"])
                    st.write("**Why flagged:**", f["explanation"])
        else:
            st.success("No configured rule was triggered. This does not prove the conversation is universally safe.")
        st.download_button("Download audit report", json.dumps(result, indent=2), file_name="voiceguard_audit.json")
    except Exception as exc:
        st.error(f"Could not audit input: {exc}")
