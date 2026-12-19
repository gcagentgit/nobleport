"""Stephanie.ai Scorecard Engine v0.1 (Staged / Contract-Derived).

Evidence Label: Mixed-Staged (derived from Pasted_content_100.txt contract tests;
original scorecard.py was unavailable in sandbox, GitHub, Notion, Drive, and Manus tasks).
All functions are deterministic, side-effect free, and fail closed with typed error codes.
"""

from __future__ import annotations

import copy
import math
from typing import Any, Iterable, Mapping, Sequence, Tuple

CTX: Tuple[str, ...] = (
    "model_id",
    "deployment_id",
    "hardware",
    "harness_version",
    "run_id",
)

ALLOWED_TIERS = frozenset({"LIVE", "STAGED", "MODELED", "REPORTED", "BLOCKED", "UNMEASURED"})
ALLOWED_COMPILE_STATUSES = frozenset({"ok", "fail", "skipped"})


class ScorecardError(ValueError):
    """Typed contract error carrying a canonical scorecard error code."""

    def __init__(self, code: str, message: str = "") -> None:
        self.code = code
        super().__init__(f"{code}: {message}" if message else code)


def _is_real_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _is_strict_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def percentile(values: Sequence[float | int], p: float | int) -> float | int:
    """Compute nearest-rank percentile for finite numeric values."""
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes)) or len(values) == 0:
        raise ScorecardError("BAD_PERCENTILE", "values must be a non-empty sequence")
    if not _is_real_number(p) or p <= 0 or p > 100:
        raise ScorecardError("BAD_PERCENTILE", "p must be a finite number in (0, 100]")

    for item in values:
        if not _is_real_number(item):
            raise ScorecardError("BAD_PERCENTILE", f"non-finite or invalid numeric value: {item!r}")

    ordered = sorted(values)
    rank = math.ceil((float(p) / 100.0) * len(ordered))
    index = max(0, min(len(ordered) - 1, rank - 1))
    return ordered[index]


def ratio(numerator: int, denominator: int) -> float:
    """Compute bounded count ratio with strict non-bool integer validation."""
    if not _is_strict_int(numerator) or not _is_strict_int(denominator):
        raise ScorecardError("BAD_RATIO", "numerator and denominator must be strict integers")
    if denominator <= 0 or numerator < 0 or numerator > denominator:
        raise ScorecardError("BAD_RATIO", "requires 0 <= numerator <= denominator and denominator > 0")
    return numerator / denominator


def _validate_request_record(record: Any) -> Tuple[bool, float, float, int]:
    if not isinstance(record, Mapping):
        raise ScorecardError("BAD_LATENCY", "record must be a mapping")
    ok = record.get("ok")
    if not isinstance(ok, bool):
        raise ScorecardError("BAD_LATENCY", "record['ok'] must be a bool")

    ttft_s = record.get("ttft_s")
    total_s = record.get("total_s")
    out_tokens = record.get("out_tokens")

    if ok:
        if not _is_real_number(ttft_s) or ttft_s < 0:
            raise ScorecardError("BAD_LATENCY", "successful record requires finite ttft_s >= 0")
        if not _is_real_number(total_s) or total_s < 0:
            raise ScorecardError("BAD_LATENCY", "successful record requires finite total_s >= 0")
        if ttft_s > total_s:
            raise ScorecardError("BAD_LATENCY", "successful record requires ttft_s <= total_s")
        if not _is_strict_int(out_tokens) or out_tokens < 0:
            raise ScorecardError("BAD_LATENCY", "successful record requires integer out_tokens >= 0")
        return True, float(ttft_s), float(total_s), out_tokens

    return False, 0.0, 0.0, 0


def latency_summary(records: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize request count, error rate, and p50/p95 latencies over valid records."""
    if not isinstance(records, Sequence) or isinstance(records, (str, bytes)) or len(records) == 0:
        raise ScorecardError("BAD_LATENCY", "records must be a non-empty sequence")

    ok_ttfts: list[float] = []
    ok_totals: list[float] = []
    errors = 0

    for record in records:
        ok, ttft_s, total_s, _ = _validate_request_record(record)
        if ok:
            ok_ttfts.append(ttft_s)
            ok_totals.append(total_s)
        else:
            errors += 1

    total_requests = len(records)
    return {
        "requests": total_requests,
        "errors": errors,
        "error_rate": errors / total_requests,
        "ttft_p50_s": percentile(ok_ttfts, 50) if ok_ttfts else None,
        "ttft_p95_s": percentile(ok_ttfts, 95) if ok_ttfts else None,
        "e2e_p50_s": percentile(ok_totals, 50) if ok_totals else None,
        "e2e_p95_s": percentile(ok_totals, 95) if ok_totals else None,
    }


def throughput(records: Sequence[Mapping[str, Any]], elapsed_s: float | int) -> dict[str, float]:
    """Compute successful request and output-token throughput, excluding failed requests."""
    if not isinstance(records, Sequence) or isinstance(records, (str, bytes)) or len(records) == 0:
        raise ScorecardError("BAD_THROUGHPUT", "records must be a non-empty sequence")
    if not _is_real_number(elapsed_s) or elapsed_s <= 0:
        raise ScorecardError("BAD_THROUGHPUT", "elapsed_s must be a finite number > 0")

    ok_requests = 0
    ok_out_tokens = 0
    for record in records:
        ok, _, _, out_tokens = _validate_request_record(record)
        if ok:
            ok_requests += 1
            ok_out_tokens += out_tokens

    return {
        "requests_per_s": ok_requests / float(elapsed_s),
        "output_tokens_per_s": ok_out_tokens / float(elapsed_s),
    }


def cost_per_request(total_cost_usd: float | int, requests: int) -> float:
    """Compute USD cost per request."""
    if not _is_real_number(total_cost_usd) or total_cost_usd < 0:
        raise ScorecardError("BAD_COST", "total_cost_usd must be finite and >= 0")
    if not _is_strict_int(requests) or requests <= 0:
        raise ScorecardError("BAD_COST", "requests must be a positive integer")
    return float(total_cost_usd) / requests


def cost_per_m_tokens(total_cost_usd: float | int, tokens: int) -> float:
    """Compute USD cost per one million tokens."""
    if not _is_real_number(total_cost_usd) or total_cost_usd < 0:
        raise ScorecardError("BAD_COST", "total_cost_usd must be finite and >= 0")
    if not _is_strict_int(tokens) or tokens <= 0:
        raise ScorecardError("BAD_COST", "tokens must be a positive integer")
    return (float(total_cost_usd) / tokens) * 1_000_000.0


def weights_bytes(num_params: int, bytes_per_param: int | float) -> int | float:
    """Compute model weight memory footprint in bytes."""
    if not _is_strict_int(num_params) or num_params <= 0:
        raise ScorecardError("BAD_MEMORY", "num_params must be a positive integer")
    if not _is_real_number(bytes_per_param) or bytes_per_param <= 0:
        raise ScorecardError("BAD_MEMORY", "bytes_per_param must be finite and > 0")
    result = num_params * bytes_per_param
    return int(result) if isinstance(bytes_per_param, int) else result


def kv_cache_bytes(
    num_layers: int,
    num_kv_heads: int,
    head_dim: int,
    seq_len: int,
    bytes_per_elem: int = 2,
    batch_size: int = 1,
) -> int:
    """Compute transformer KV-cache memory in bytes (2 tensors for K and V)."""
    for label, value in (
        ("num_layers", num_layers),
        ("num_kv_heads", num_kv_heads),
        ("head_dim", head_dim),
        ("seq_len", seq_len),
        ("bytes_per_elem", bytes_per_elem),
        ("batch_size", batch_size),
    ):
        if not _is_strict_int(value) or value <= 0:
            raise ScorecardError("BAD_MEMORY", f"{label} must be a positive integer")
    return 2 * num_layers * num_kv_heads * head_dim * seq_len * bytes_per_elem * batch_size


def compute(register: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and summarize a scorecard metric register without mutating input."""
    if not isinstance(register, Mapping):
        raise ScorecardError("BAD_REGISTER", "register must be a mapping")
    metrics = register.get("metrics")
    if not isinstance(metrics, Sequence) or isinstance(metrics, (str, bytes)):
        raise ScorecardError("BAD_REGISTER", "register['metrics'] must be a sequence")

    # Defensive deep copy ensures callers' register is never mutated.
    snapshot = copy.deepcopy(dict(register))
    seen_ids: set[str] = set()
    tier_counts: dict[str, int] = {}
    live_measured = 0
    provenance_linked = 0

    for entry in snapshot["metrics"]:
        if not isinstance(entry, Mapping):
            raise ScorecardError("BAD_REGISTER", "each metric entry must be a mapping")
        metric_id = entry.get("id")
        if not isinstance(metric_id, str) or not metric_id.strip():
            raise ScorecardError("BAD_REGISTER", "metric id must be a non-empty string")
        if metric_id in seen_ids:
            raise ScorecardError("DUPLICATE_ID", f"duplicate metric id: {metric_id}")
        seen_ids.add(metric_id)

        tier = entry.get("tier", "UNMEASURED")
        if not isinstance(tier, str) or tier not in ALLOWED_TIERS:
            raise ScorecardError("BAD_REGISTER", f"unsupported tier: {tier!r}")
        tier_counts[tier] = tier_counts.get(tier, 0) + 1

        if tier == "LIVE":
            value = entry.get("value")
            if value is None or not _is_real_number(value):
                raise ScorecardError("LIVE_INCOMPLETE", f"{metric_id}: LIVE metric requires finite numeric value")

            measured_at = entry.get("measured_at")
            if not isinstance(measured_at, str) or not measured_at.strip():
                raise ScorecardError("LIVE_INCOMPLETE", f"{metric_id}: LIVE metric requires measured_at")

            context = entry.get("context")
            if not isinstance(context, Mapping):
                raise ScorecardError("LIVE_INCOMPLETE", f"{metric_id}: LIVE metric requires context mapping")

            for key in CTX:
                ctx_val = context.get(key)
                if not isinstance(ctx_val, str) or not ctx_val.strip():
                    raise ScorecardError("LIVE_INCOMPLETE", f"{metric_id}: missing required context field '{key}'")

            live_measured += 1
            if isinstance(entry.get("provenance_receipt_sha256"), str) and len(entry["provenance_receipt_sha256"]) == 64:
                provenance_linked += 1

    total = len(snapshot["metrics"])
    return {
        "total_metrics": total,
        "live_measured": live_measured,
        "live_coverage_pct": (live_measured / total * 100.0) if total else 0.0,
        "provenance_linked": provenance_linked,
        "tier_counts": tier_counts,
    }


def compile_summary(results: Iterable[Tuple[str, str]]) -> dict[str, Any]:
    """Summarize compile checks while keeping skipped files separate from pass/fail."""
    ok = 0
    fail = 0
    skipped = 0

    for item in results:
        if not isinstance(item, Sequence) or len(item) != 2:
            raise ScorecardError("BAD_COMPILE", "each compile result must be a (filename, status) pair")
        filename, status = item[0], item[1]
        if not isinstance(filename, str) or not filename.strip():
            raise ScorecardError("BAD_COMPILE", "filename must be a non-empty string")
        if status not in ALLOWED_COMPILE_STATUSES:
            raise ScorecardError("BAD_COMPILE", f"invalid compile status: {status!r}")
        if status == "ok":
            ok += 1
        elif status == "fail":
            fail += 1
        else:
            skipped += 1

    attempted = ok + fail
    compiled_pct = (ok / attempted * 100.0) if attempted > 0 else 0.0
    return {
        "ok": ok,
        "fail": fail,
        "skipped": skipped,
        "attempted": attempted,
        "compiled_pct": compiled_pct,
    }
