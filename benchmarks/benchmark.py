"""Local synthetic microbenchmark; not a production load test.

Run from the repository root:
    python -m benchmarks.benchmark --iterations 10000
"""

import argparse
import platform
import time

from src.audit import audit_conversation


SAMPLE = {
    "conversation_id": "BENCHMARK-CALL",
    "utterances": [
        {"speaker": "customer", "text": "I need help with my account."},
        {"speaker": "agent", "text": "Never share your password with anyone."},
        {"speaker": "agent", "text": "Please tell me your OTP."},
        {"speaker": "agent", "text": "This is a risk-free investment with guaranteed profit."},
    ],
}


def percentile(values, pct):
    values = sorted(values)
    if not values:
        return 0.0
    index = min(len(values) - 1, max(0, int(round((pct / 100) * (len(values) - 1)))))
    return values[index]


def main(iterations):
    latencies = []
    start_all = time.perf_counter()

    for i in range(iterations):
        payload = {
            "conversation_id": f"BENCH-{i}",
            "utterances": SAMPLE["utterances"],
        }
        start = time.perf_counter()
        result = audit_conversation(payload)
        latencies.append((time.perf_counter() - start) * 1000)
        if result["invariant_errors"]:
            raise RuntimeError(result["invariant_errors"])

    elapsed = time.perf_counter() - start_all
    print("VOICEGUARD AI — synthetic audit microbenchmark")
    print(f"Python: {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Iterations: {iterations}")
    print(f"Total elapsed: {elapsed:.6f} seconds")
    print(f"Throughput: {iterations / elapsed:.2f} audits/second")
    print(f"Latency p50: {percentile(latencies, 50):.4f} ms")
    print(f"Latency p95: {percentile(latencies, 95):.4f} ms")
    print(f"Latency p99: {percentile(latencies, 99):.4f} ms")
    print("NOTE: single-process synthetic microbenchmark, not a production load test.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--iterations", type=int, default=10000)
    args = parser.parse_args()
    if args.iterations < 1:
        parser.error("--iterations must be at least 1")
    main(args.iterations)
