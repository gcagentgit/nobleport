"""Scorecard v0.1 + ExpandedCoverage + Provenance Contract Test Suite.

Uses explicit imports and direct `import math` per Pasted_content_100.txt recommendation.
"""

from __future__ import annotations

import copy
import json
import math
import pathlib
import unittest

from eval.provenance import compute_receipt_sha256, stamp_receipt, verify_live_metric_provenance
from eval.scorecard import (
    CTX,
    ScorecardError,
    compile_summary,
    compute,
    cost_per_m_tokens,
    cost_per_request,
    kv_cache_bytes,
    latency_summary,
    percentile,
    ratio,
    throughput,
    weights_bytes,
)

REGISTER_PATH = pathlib.Path(__file__).resolve().parent.parent / "eval" / "scorecard_register.json"
with REGISTER_PATH.open("r", encoding="utf-8") as _fh:
    REG = json.load(_fh)

GOOD_CTX = {
    "model_id": "stephanie-ai-v1.0-staged",
    "deployment_id": "nobleport-staging-us-east-1",
    "hardware": "1xH100-80GB",
    "harness_version": "scorecard-harness-0.1.0",
    "run_id": "run-20261219-024500-et",
}


def err(fn, *args, **kwargs):
    """Invoke fn and return ScorecardError.code if raised, otherwise None."""
    try:
        fn(*args, **kwargs)
    except ScorecardError as exc:
        return exc.code
    return None


class BaselineContract(unittest.TestCase):
    """Core baseline checks ensuring math, register loading, and error paths work."""

    def test_math_sanity_and_register_load(self):
        self.assertTrue(math.isfinite(cost_per_m_tokens(2.5, 500_000)))
        self.assertEqual(cost_per_m_tokens(2.5, 500_000), 5.0)
        summary = compute(REG)
        self.assertEqual(summary["total_metrics"], 5)
        self.assertEqual(summary["live_measured"], 0)
        self.assertEqual(summary["live_coverage_pct"], 0.0)

    def test_empty_inputs_fail_closed(self):
        self.assertEqual(err(percentile, [], 50), "BAD_PERCENTILE")
        self.assertEqual(err(latency_summary, []), "BAD_LATENCY")
        self.assertEqual(err(throughput, [], 1.0), "BAD_THROUGHPUT")
        self.assertEqual(err(ratio, 1, 0), "BAD_RATIO")

    def test_latency_rejects_ttft_greater_than_total(self):
        bad = [{"ok": True, "ttft_s": 2.0, "total_s": 1.0, "out_tokens": 10}]
        self.assertEqual(err(latency_summary, bad), "BAD_LATENCY")


class ExpandedCoverage(unittest.TestCase):
    """Additional contract tests for scorecard v0.1.
    Error codes not already established by the original tests may need
    to be aligned with scorecard.py after reviewing the implementation.
    """
    def test_percentile_boundaries(self):
        values = [1, 2, 3, 4, 5]
        # The original tests establish nearest-rank percentile behavior.
        self.assertEqual(percentile(values, 1), 1)
        self.assertEqual(percentile(values, 20), 1)
        self.assertEqual(percentile(values, 100), 5)
        # Ordering the input should not change the answer.
        self.assertEqual(percentile(list(reversed(values)), 50), 3)
    def test_percentile_rejects_nonfinite_values(self):
        for values in (
            [1, float("nan")],
            [1, float("inf")],
            [1, float("-inf")],
        ):
            with self.subTest(values=values):
                self.assertIsNotNone(err(percentile, values, 50))
    def test_ratio_boundaries(self):
        self.assertEqual(ratio(0, 10), 0.0)
        self.assertEqual(ratio(10, 10), 1.0)
        for numerator, denominator in (
            (False, 1),
            (1, True),
            (1, -1),
            (1.5, 2),
        ):
            with self.subTest(
                numerator=numerator,
                denominator=denominator,
            ):
                self.assertEqual(
                    err(ratio, numerator, denominator),
                    "BAD_RATIO",
                )
    def test_latency_mixed_successes_and_failures(self):
        records = [
            {
                "ok": True,
                "ttft_s": 0.5,
                "total_s": 2.5,
                "out_tokens": 200,
            },
            {
                "ok": False,
                "ttft_s": 0,
                "total_s": 0,
                "out_tokens": 0,
            },
        ]
        summary = latency_summary(records)
        self.assertEqual(summary["requests"], 2)
        self.assertEqual(summary["errors"], 1)
        self.assertEqual(summary["error_rate"], 0.5)
        self.assertEqual(summary["ttft_p50_s"], 0.5)
        self.assertEqual(summary["e2e_p95_s"], 2.5)
    def test_latency_rejects_impossible_success(self):
        cases = [
            {
                "ok": True,
                "ttft_s": -0.1,
                "total_s": 1.0,
                "out_tokens": 10,
            },
            {
                "ok": True,
                "ttft_s": 0.1,
                "total_s": 1.0,
                "out_tokens": -1,
            },
            {
                "ok": True,
                "ttft_s": 0.1,
                "total_s": float("nan"),
                "out_tokens": 10,
            },
        ]
        for record in cases:
            with self.subTest(record=record):
                self.assertIsNotNone(err(latency_summary, [record]))
    def test_throughput_excludes_failed_requests(self):
        records = [
            {
                "ok": True,
                "ttft_s": 0.1,
                "total_s": 1.0,
                "out_tokens": 100,
            },
            {
                "ok": False,
                "ttft_s": 0,
                "total_s": 0,
                "out_tokens": 0,
            },
        ]
        result = throughput(records, 2.0)
        self.assertEqual(result["requests_per_s"], 0.5)
        self.assertEqual(result["output_tokens_per_s"], 50.0)
    def test_cost_zero_and_positive_values(self):
        self.assertEqual(cost_per_request(0.0, 10), 0.0)
        self.assertEqual(cost_per_m_tokens(0.0, 1000), 0.0)
        self.assertEqual(cost_per_request(12.0, 3), 4.0)
    def test_memory_calculations_scale_linearly(self):
        base_weights = weights_bytes(1_000_000, 2)
        self.assertEqual(weights_bytes(2_000_000, 2), 2 * base_weights)
        base_cache = kv_cache_bytes(4, 2, 8, 100)
        self.assertEqual(kv_cache_bytes(4, 2, 8, 200), 2 * base_cache)
        self.assertEqual(kv_cache_bytes(8, 2, 8, 100), 2 * base_cache)
    def test_live_zero_is_a_valid_value(self):
        """Zero must not be mistaken for an absent measurement."""
        register = copy.deepcopy(REG)
        register["metrics"][0].update(
            tier="LIVE",
            value=0,
            measured_at="2026-12-19",
            context=dict(GOOD_CTX),
        )
        self.assertEqual(compute(register)["live_measured"], 1)
    def test_each_live_context_field_is_required(self):
        register = copy.deepcopy(REG)
        register["metrics"][0].update(
            tier="LIVE",
            value=1,
            measured_at="2026-12-19",
            context=dict(GOOD_CTX),
        )
        for key in CTX:
            with self.subTest(missing=key):
                changed = copy.deepcopy(register)
                del changed["metrics"][0]["context"][key]
                self.assertEqual(
                    err(compute, changed),
                    "LIVE_INCOMPLETE",
                )
    def test_register_rejects_duplicate_ids(self):
        register = copy.deepcopy(REG)
        register["metrics"][1]["id"] = register["metrics"][0]["id"]
        self.assertEqual(err(compute, register), "DUPLICATE_ID")
    def test_compute_does_not_modify_register(self):
        before = copy.deepcopy(REG)
        compute(REG)
        self.assertEqual(REG, before)
    def test_compile_summary_keeps_skips_separate(self):
        result = compile_summary([
            ("one.py", "ok"),
            ("two.py", "fail"),
            ("three.js", "skipped"),
        ])
        self.assertEqual(result["ok"], 1)
        self.assertEqual(result["fail"], 1)
        self.assertEqual(result["skipped"], 1)
        self.assertEqual(result["compiled_pct"], 50.0)
    def test_all_skipped_is_not_a_compile_pass(self):
        result = compile_summary([
            ("one.js", "skipped"),
            ("two.js", "skipped"),
        ])
        self.assertEqual(result["ok"], 0)
        self.assertEqual(result["fail"], 0)
        self.assertEqual(result["skipped"], 2)
        self.assertEqual(result["compiled_pct"], 0.0)


class ProvenanceVerificationTests(unittest.TestCase):
    """Tests enforcing the boundary between metadata presence and real model provenance."""

    def _build_receipt(self, approval_status: str = "APPROVED") -> dict:
        raw = {
            "schema_version": "1.0.0",
            "truth_label": "Modeled",
            "model_identity": {
                "model_id": GOOD_CTX["model_id"],
                "model_weights_or_snapshot_digest": "sha256:" + "a" * 64,
                "deployment_id": GOOD_CTX["deployment_id"],
                "endpoint_sha256": "sha256:" + "b" * 64,
                "hardware": GOOD_CTX["hardware"],
            },
            "run_trace": {
                "run_id": GOOD_CTX["run_id"],
                "harness_version": GOOD_CTX["harness_version"],
                "harness_git_commit": "1a2b3c4",
                "started_at_et": "2026-12-19T02:40:00-05:00",
                "completed_at_et": "2026-12-19T02:45:00-05:00",
                "dataset_sha256": "sha256:" + "c" * 64,
                "raw_log_sha256": "sha256:" + "d" * 64,
                "request_count": 50,
                "error_count": 0,
            },
            "metrics_bound": [
                {
                    "id": REG["metrics"][0]["id"],
                    "value": 0.42,
                    "measured_at": "2026-12-19",
                }
            ],
            "privacy_boundary": {
                "pii_redacted": True,
                "project_data_offchain": True,
                "onchain_payload_type": "sha256-hash-commitment-only",
            },
            "attestation": {
                "canonical_payload_sha256": "",
                "ipfs_cid_v1": None,
                "arweave_tx_id": None,
                "arbitrum_anchor_tx": None,
                "human_approver": "Michael F. O'Rourke",
                "approval_status": approval_status,
            },
        }
        return stamp_receipt(raw)

    def test_valid_approved_receipt_verifies(self):
        receipt = self._build_receipt("APPROVED")
        metric = copy.deepcopy(REG["metrics"][0])
        metric.update(
            tier="LIVE",
            value=0.42,
            measured_at="2026-12-19",
            context=dict(GOOD_CTX),
            provenance_receipt_sha256=receipt["attestation"]["canonical_payload_sha256"],
        )
        ok, reasons = verify_live_metric_provenance(metric, receipt)
        self.assertTrue(ok, reasons)

    def test_unapproved_or_tampered_receipt_fails(self):
        pending_receipt = self._build_receipt("PENDING_HUMAN_APPROVAL")
        metric = copy.deepcopy(REG["metrics"][0])
        metric.update(
            tier="LIVE",
            value=0.42,
            measured_at="2026-12-19",
            context=dict(GOOD_CTX),
            provenance_receipt_sha256=pending_receipt["attestation"]["canonical_payload_sha256"],
        )
        ok, reasons = verify_live_metric_provenance(metric, pending_receipt)
        self.assertFalse(ok)
        self.assertTrue(any("human approval gate" in r for r in reasons))

        tampered = self._build_receipt("APPROVED")
        tampered["metrics_bound"][0]["value"] = 0.01
        self.assertNotEqual(
            compute_receipt_sha256(tampered),
            tampered["attestation"]["canonical_payload_sha256"],
        )
        ok2, reasons2 = verify_live_metric_provenance(metric, tampered)
        self.assertFalse(ok2)
        self.assertTrue(any("canonical_payload_sha256 mismatch" in r for r in reasons2))


if __name__ == "__main__":
    unittest.main()
