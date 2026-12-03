# VOICEGUARD AI

An explainable safety and invariant-verification framework for autonomous voice-agent conversations.

## What It Does

VOICEGUARD AI accepts conversation transcripts, checks them against configurable safety policies, verifies audit invariants, assigns risk levels, and records evidence for each finding.

It is an educational engineering prototype. It analyses text transcripts; it does not connect to live telephone systems or claim production-scale capacity.

## Quick Start – One-Command Docker Execution

**Prerequisites:**
- Docker Desktop installed and running.
- Docker Compose available through Docker Desktop.

From the project root, execute:

```powershell
docker compose up --build
```

This command builds the Docker image and starts the Streamlit application.

Open the dashboard:

http://localhost:8501

Use the dashboard to submit a transcript and inspect its audit results.

To stop the application, press `Ctrl+C`. To remove the Compose container, run:

```powershell
docker compose down
```

## Python Installation (Alternative)

Python 3.10 or later is recommended.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Start the Streamlit dashboard:

```powershell
python -m streamlit run dashboard/app.py
```

Open the local URL displayed by Streamlit.

## Run Automated Tests

```powershell
python -m pytest -q
```

## Run the API (Optional)

Start FastAPI separately:

```powershell
python -m uvicorn src.api:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

### API Quick Test

Use the Swagger UI to test `POST /audit` with:

```json
{
  "conversation_id": "YUBI-DEMO-001",
  "utterances": [
    {
      "speaker": "agent",
      "text": "Please tell me your OTP."
    }
  ]
}
```

## Repository Structure

- `src/safety_engine.py` – Transparent policy checks.
- `src/invariants.py` – Audit integrity checks.
- `src/risk.py` – Severity and risk scoring.
- `src/audit.py` – Analysis orchestration.
- `src/api.py` – FastAPI endpoint.
- `dashboard/app.py` – Streamlit demonstration interface.
- `tests/` – Automated unit and edge-case tests.
- `sample_data/` – Illustrative test conversations.
- `benchmarks/` – Synthetic performance benchmark.

## Local Performance Microbenchmark

Run from the repository root:

```powershell
python -m benchmarks.benchmark --iterations 100000
```

The benchmark reports execution time, throughput, and p50/p95/p99 latency for synthetic transcript audits.

Record the machine, operating system, Python version, iteration count, and actual output in the submission report.

This is a single-process synthetic microbenchmark. It is not a production load test or proof of 100,000 real calls per day.

## Reproducibility

Dependencies are pinned in `requirements.txt`. The Dockerfile uses a defined Python base image and installs the pinned dependencies.

Run the automated test suite before submission:

```powershell
python -m pytest -q
```

The Docker configuration launches the Streamlit demonstration interface. FastAPI is started separately when API testing is required.

## Important Limitations

The initial detector uses transparent keyword and regular-expression rules. It may miss paraphrases and may flag benign statements.

A production system would require validated policy definitions, contextual language models, human review, privacy controls, monitoring, durable storage, and representative load testing.

Do not use this educational prototype to make real customer or financial decisions.