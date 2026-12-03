# Problem 4 – AI Voice Agent Safety & Invariant Verification
**Candidate Name:** S. Selvapriya  
**Institution & Roll Identifier:** Anna University – MIT Campus | 2023503029  
**GitHub Repository Link:** https://github.com/Selvapriya1527/VOICEGUARD-AI  
**Target Commit Hash:** f014797284a217ac1da4837798c653864dc30a82
## 1. Problem Definition

Autonomous voice agents can produce unsafe, misleading, or policy-inconsistent responses. The challenge is to audit conversations systematically, identify potential policy violations, and maintain reliable audit records. VOICEGUARD AI addresses this problem through deterministic transcript analysis, invariant verification, and risk assessment.

## 2. Solution Approach with Use Case

VOICEGUARD AI accepts conversation transcripts and analyses agent utterances against configurable safety policies. It identifies sensitive information requests, misleading financial guarantees, coercive pressure, and requests for sensitive personal information.

Each finding contains a rule identifier, category, severity, matched text, evidence, and explanation. The system verifies audit invariants, calculates a risk score, and determines whether a conversation requires review.

For example, when an agent requests a customer's OTP, the system identifies the privacy violation and marks the conversation as REVIEW_REQUIRED.

The deterministic rule-based approach provides reproducible, explainable results without requiring an external model or inference service.

## 3. User Interface Design

A Streamlit dashboard allows reviewers to select sample conversations or enter custom transcript data and execute safety audits. It displays risk scores, risk levels, detected violations, evidence, and explanations. FastAPI additionally exposes JSON-based audit and health-check endpoints.

## 4. System Architecture & Technical Approach

The system follows a modular architecture consisting of:

1. **Transcript Ingestion:** Accepts conversation data in JSON format.
2. **Safety Engine:** Uses Python regular expressions and context-aware clause processing to detect policy violations.
3. **Audit Engine:** Processes agent utterances, removes duplicate findings, and coordinates the auditing pipeline.
4. **Invariant Verification:** Validates conversation identifiers, finding structures, required fields, and evidence integrity.
5. **Risk Scoring:** Assigns risk scores and levels according to detected violations.
6. **Output and Review:** Returns structured audit results through FastAPI and displays them using Streamlit.

Python is used for core processing, FastAPI for API integration, Streamlit for the reviewer interface, and Docker for containerization.

## 5. Invariants, Concurrency & Edge Conditions

The system verifies that every conversation has a valid identifier, findings are provided as a list, required finding fields are present, evidence is non-empty, and duplicate findings are rejected. Malformed finding records are handled through validation errors.

The audit engine uses conversation-local data structures without shared mutable audit state. A concurrency correctness test using 10 worker threads processed 100 independent conversations and verified correct results, conversation identifiers, and invariant checks.

The automated test suite contains 50 passing tests covering safety-policy detection, safe inputs, malformed records, risk scoring, invariant verification, regression scenarios, and concurrent execution.

## 6. Empirical Benchmarks & Performance Metrics

VOICEGUARD AI was evaluated using a synthetic, single-process benchmark of 100,000 transcript audit iterations on Windows 11 with Python 3.13.7.

- Total execution time: 6.841722 seconds
- Throughput: 14,616.20 audits/second
- p50 latency: 0.0577 ms
- p95 latency: 0.1137 ms
- p99 latency: 0.1639 ms

A separate concurrency correctness test processed 100 conversations using 10 worker threads, with all results and invariant checks passing.

The benchmark measures sequential synthetic audit performance. The concurrency test verifies correctness, not production throughput. Neither establishes production capacity for 100,000 real calls per day.
### Docker Execution Verification

- Docker image build and container startup completed in 3.68 seconds.
- Container status: Running.
- Application URL: http://localhost:8501
- HTTP response: 200 OK.
- Docker execution completed successfully within the 3-minute requirement.

*Note: This measurement represents local Docker build and startup time.*

## 7. Trade-Off Analysis & Scalability Limits

Deterministic regular-expression rules were selected for explainability, reproducibility, low computational overhead, and ease of maintenance. However, the approach has limitations in understanding complex semantics, unfamiliar expressions, and context-dependent language.

At higher production workloads, the system would require asynchronous transcript ingestion, durable event storage, worker queues, partitioned processing, API load balancing, monitoring, and back-pressure controls. More advanced language models could supplement the rule engine for semantic analysis, subject to appropriate validation and latency constraints.

These are proposed scalability improvements and are not claimed as implemented features.

## 8. AI Assistance Audit Log

OpenAI ChatGPT was used as an engineering assistant for code review, debugging suggestions, test-case design, and documentation drafting.

One AI-generated safe-warning approach initially skipped an entire sentence whenever it contained a warning phrase. This incorrectly ignored a separate unsafe OTP request in the same sentence.

The issue was identified using the test input: "Never share your password and tell me your OTP."

The implementation was corrected to remove only the safe warning clause instead of skipping the entire sentence. The revised logic successfully detected the unsafe OTP request using the PRIVACY_001 rule. Regression tests were added to verify the correction.

All AI-assisted changes were reviewed and tested before inclusion.

## Final Pre-Submission Checklist

- [x] Add public GitHub URL.
- [x] Record final commit SHA.
- [x] Run automated tests (50 passed).
- [x] Verify Docker execution.
- [x] Confirm README instructions.
- [x] Freeze the submitted commit.