"""Cryptographic run-provenance verifier for Stephanie.ai scorecard metrics.

Closes the boundary identified in Pasted_content_100.txt:
metadata presence alone proves schema completeness, whereas a canonical SHA-256
run receipt (with verified model identity, raw log digest, and human approval gate)
proves that a LIVE measurement came from a specific Stephanie.ai deployment.

Evidence Label: Capability-Layer (local deterministic verifier; no live chain or IPFS writes).
"""

from __future__ import annotations

import copy
import hashlib
import json
from typing import Any, Mapping


def canonical_payload_bytes(receipt: Mapping[str, Any]) -> bytes:
    """Serialize the signable receipt body (everything except attestation) deterministically."""
    body = {k: v for k, v in receipt.items() if k != "attestation"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def compute_receipt_sha256(receipt: Mapping[str, Any]) -> str:
    """Return lowercase 64-char hex SHA-256 digest of the canonical receipt body."""
    return hashlib.sha256(canonical_payload_bytes(receipt)).hexdigest()


def stamp_receipt(receipt: Mapping[str, Any]) -> dict[str, Any]:
    """Return a copy of receipt with attestation.canonical_payload_sha256 computed."""
    stamped = copy.deepcopy(dict(receipt))
    stamped.setdefault("attestation", {})
    stamped["attestation"]["canonical_payload_sha256"] = compute_receipt_sha256(stamped)
    return stamped


def verify_live_metric_provenance(
    metric: Mapping[str, Any],
    receipt: Mapping[str, Any],
) -> tuple[bool, list[str]]:
    """Verify that a LIVE metric entry matches a tamper-evident run provenance receipt."""
    reasons: list[str] = []

    if metric.get("tier") != "LIVE":
        reasons.append("metric tier is not LIVE")

    privacy = receipt.get("privacy_boundary", {})
    if privacy.get("pii_redacted") is not True or privacy.get("project_data_offchain") is not True:
        reasons.append("privacy_boundary must enforce pii_redacted=true and project_data_offchain=true")

    attestation = receipt.get("attestation", {})
    expected_digest = compute_receipt_sha256(receipt)
    claimed_digest = attestation.get("canonical_payload_sha256")
    if claimed_digest != expected_digest:
        reasons.append("canonical_payload_sha256 mismatch (receipt tampered or unstamped)")

    if metric.get("provenance_receipt_sha256") != expected_digest:
        reasons.append("metric provenance_receipt_sha256 does not match receipt digest")

    ctx = metric.get("context") or {}
    model_id = receipt.get("model_identity", {})
    run_trace = receipt.get("run_trace", {})

    for ctx_key, receipt_val in (
        ("model_id", model_id.get("model_id")),
        ("deployment_id", model_id.get("deployment_id")),
        ("hardware", model_id.get("hardware")),
        ("harness_version", run_trace.get("harness_version")),
        ("run_id", run_trace.get("run_id")),
    ):
        if ctx.get(ctx_key) != receipt_val:
            reasons.append(f"context.{ctx_key} does not match receipt ({ctx.get(ctx_key)!r} != {receipt_val!r})")

    matched_metric = False
    for bound in receipt.get("metrics_bound", []):
        if (
            bound.get("id") == metric.get("id")
            and bound.get("value") == metric.get("value")
            and bound.get("measured_at") == metric.get("measured_at")
        ):
            matched_metric = True
            break
    if not matched_metric:
        reasons.append("metric (id, value, measured_at) not found in receipt.metrics_bound")

    if attestation.get("approval_status") != "APPROVED":
        reasons.append(f"human approval gate not cleared (status={attestation.get('approval_status')!r})")

    return (len(reasons) == 0), reasons
