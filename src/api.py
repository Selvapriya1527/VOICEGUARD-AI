"""Optional FastAPI interface."""
from fastapi import FastAPI, HTTPException
from src.audit import audit_conversation

app = FastAPI(title="VOICEGUARD AI", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/audit")
def audit(payload: dict):
    try:
        return audit_conversation(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
