#!/usr/bin/env python3
"""Verify the seven remediation gates for the Haven't.ai control loop.

Exit 0 only when all seven gates pass. A gate that cannot be checked returns
ERROR and fails closed. Run from the repository root:

    python3 reports/analysis/assets/verify_gates.py
    python3 reports/analysis/assets/verify_gates.py --json > gate_scorecard.json

Gates 2-4 read GitHub through the authenticated `gh` CLI. Gates 1 and 5-7 read
repository evidence files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_REPO = "gcagentgit/nobleport"
ACTION_LABEL = "action"
DUE_RE = re.compile(r"(?im)^\s*(?:due|due date)\s*:\s*(\d{4}-\d{2}-\d{2})\s*$")
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def gh_json(path: str, repo: str):
    proc = subprocess.run(
        ["gh", "api", f"repos/{repo}/{path}".rstrip("/")],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        message = (proc.stderr or proc.stdout).strip().splitlines()
        return None, message[0][:300] if message else "gh api failed"
    try:
        return json.loads(proc.stdout), None
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON from gh: {exc}"


def field(text: str, name: str) -> str:
    pattern = (
        rf"(?im)^\s*[-*]?\s*\**\s*{re.escape(name)}\s*\**\s*:\s*\**\s*(.+?)\s*\**\s*$"
    )
    match = re.search(pattern, text)
    return match.group(1).strip().strip("*").strip() if match else ""


def gate1_control_owner(root: Path):
    path = root / "reports/actions/CONTROL_OWNER.md"
    if not path.exists():
        return "FAIL", "missing reports/actions/CONTROL_OWNER.md"
    text = path.read_text(encoding="utf-8")
    name = field(text, "Name")
    authority = field(text, "Authority").lower()
    scope = field(text, "Scope")
    effective = field(text, "Effective")
    if not name or "tbd" in name.lower():
        return "FAIL", "Name is empty or TBD"
    if not scope or "tbd" in scope.lower():
        return "FAIL", "Scope is empty or TBD"
    missing = [word for word in ("assign", "close", "escalate") if word not in authority]
    if missing:
        return "FAIL", f"authority missing: {', '.join(missing)}"
    if not DATE_RE.fullmatch(effective):
        return "FAIL", "Effective date missing or not YYYY-MM-DD"
    return "PASS", f"{name}, effective {effective}"


def gate2_action_record(repo: str):
    data, error = gh_json("issues?state=all&per_page=100", repo)
    if data is None:
        return "ERROR", error
    issues = [item for item in data if "pull_request" not in item]
    qualified = []
    for item in issues:
        labels = {label["name"] for label in item.get("labels", [])}
        has_due = bool(DUE_RE.search(item.get("body") or ""))
        if ACTION_LABEL in labels and item.get("assignees") and has_due:
            qualified.append(item)
    closed = sum(1 for item in qualified if item["state"] == "closed")
    detail = (
        f"{len(qualified)} issues labeled '{ACTION_LABEL}' with assignee and due date "
        f"({closed} closed, {len(issues)} issues total)"
    )
    return ("PASS" if len(qualified) >= 10 else "FAIL"), detail


def _rule_map(ruleset: dict) -> dict:
    return {rule["type"]: rule.get("parameters", {}) for rule in ruleset.get("rules", [])}


def _ref_matches(pattern: str, branch: str):
    """Match a ruleset ref pattern to a branch. None means it cannot be evaluated."""
    if pattern in ("~ALL", "~DEFAULT_BRANCH"):
        return True
    if any(char in pattern for char in "[]{}\\"):
        return None
    regex = ""
    for token in re.split(r"(\*\*/|\*\*|\*|\?)", pattern):
        regex += {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*", "?": "[^/]"}.get(
            token, re.escape(token)
        )
    return re.fullmatch(regex, f"refs/heads/{branch}") is not None


def _protects_default(ruleset: dict, branch: str) -> bool:
    """True only when the default branch is included and not excluded.

    Patterns that cannot be evaluated count against protection (fail closed).
    """
    conditions = (ruleset.get("conditions") or {}).get("ref_name") or {}
    included = any(_ref_matches(item, branch) is True for item in conditions.get("include") or [])
    excluded = any(
        _ref_matches(item, branch) is not False for item in conditions.get("exclude") or []
    )
    return included and not excluded


def _exception_signed(root: Path) -> bool:
    path = root / "reports/actions/SOLO_MAINTAINER_EXCEPTION.md"
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8").lower()
    return all(term in text for term in ("24", "cooling-off", "post-merge review"))


def gate3_merge_protection(root: Path, repo: str):
    metadata, error = gh_json("", repo)
    if metadata is None:
        return "ERROR", error
    branch = metadata["default_branch"]
    rulesets, error = gh_json("rulesets", repo)
    if rulesets is None:
        return "ERROR", error
    for summary in rulesets:
        if summary.get("target") != "branch" or summary.get("enforcement") != "active":
            continue
        full, _ = gh_json(f"rulesets/{summary['id']}", repo)
        if not full or not _protects_default(full, branch):
            continue
        rules = _rule_map(full)
        review = rules.get("pull_request", {})
        checks = rules.get("required_status_checks", {})
        contexts = [item.get("context") for item in checks.get("required_status_checks", [])]
        approvals = review.get("required_approving_review_count", 0)
        if approvals >= 1 and "build" in contexts:
            return "PASS", (
                f"ruleset '{summary['name']}' active on default branch: PR + "
                f"{approvals} approval + checks {contexts}"
            )
        if "pull_request" in rules and "build" in contexts and _exception_signed(root):
            return "EXCEPTION", (
                f"ruleset '{summary['name']}' active: PR + checks {contexts}, but 0 required "
                "approvals under the signed exception (amber)"
            )
    protection, _ = gh_json(f"branches/{branch}/protection", repo)
    if protection:
        review = protection.get("required_pull_request_reviews") or {}
        checks = protection.get("required_status_checks") or {}
        contexts = checks.get("contexts", [])
        approvals = review.get("required_approving_review_count", 0)
        if approvals >= 1 and "build" in contexts:
            return "PASS", f"classic protection: {approvals} approval + checks {contexts}"
    return "FAIL", "no active rule requires a PR, one approval, and the 'build' check"


def _can_review(collaborator: dict) -> bool:
    """A human whose approval counts: GitHub needs write access or higher."""
    if collaborator.get("type") == "Bot" or collaborator["login"].endswith("[bot]"):
        return False
    permissions = collaborator.get("permissions") or {}
    return any(permissions.get(level) for level in ("push", "maintain", "admin"))


def gate4_independent_review(root: Path, repo: str):
    data, error = gh_json("collaborators?per_page=100", repo)
    if data is None:
        return "ERROR", error
    humans = sorted(item["login"] for item in data if _can_review(item))
    if len(humans) >= 2:
        return "PASS", f"{len(humans)} human collaborators with write access: {', '.join(humans)}"
    path = root / "reports/actions/SOLO_MAINTAINER_EXCEPTION.md"
    if path.exists():
        text = path.read_text(encoding="utf-8").lower()
        missing = [term for term in ("24", "cooling-off", "post-merge review") if term not in text]
        if missing:
            return "FAIL", f"exception file missing: {', '.join(missing)}"
        return "EXCEPTION", (
            f"{len(humans)} human collaborator with write access; documented exception present "
            "(amber, not a full pass)"
        )
    return "FAIL", f"{len(humans)} human collaborator with write access and no exception file"


def gate5_revenue_ownership(root: Path):
    path = root / "reports/analysis/evidence/revenue_project_ownership.md"
    if not path.exists():
        return "FAIL", "missing revenue project ownership record"
    text = path.read_text(encoding="utf-8")
    keys = ("project ref", "organization", "owner", "url", "verified")
    values = {key: field(text, key) for key in keys}
    missing = [key for key, value in values.items() if not value or "tbd" in value.lower()]
    if missing:
        return "FAIL", f"missing fields: {', '.join(missing)}"
    match = DATE_RE.search(values["verified"])
    if not match:
        return "FAIL", "verified date not YYYY-MM-DD"
    verified = datetime.strptime(match.group(1), "%Y-%m-%d").date()
    age = (datetime.now(timezone.utc).date() - verified).days
    if age > 7:
        return "FAIL", f"verification is {age} days old (max 7)"
    return "PASS", f"{values['project ref']} owned by {values['owner']}, verified {verified}"


READ_ONLY_PRIVILEGES = {"select", "usage", "execute", "connect"}


def _reporter_excess_grants(sql: str) -> list[str]:
    """Privileges or roles granted to revenue_reporter beyond read-only ones."""
    sql = re.sub(r"--[^\n]*|/\*.*?\*/", " ", sql, flags=re.S).lower()
    excess = set()
    for match in re.finditer(r"\bgrant\s+([^;]+?)\s+to\s+([^;]+)", sql):
        granted, grantees = match.groups()
        if not re.search(r"\brevenue_reporter\b", grantees):
            continue
        privileges = re.sub(r"\([^)]*\)", "", re.split(r"\s+on\s+", granted)[0])
        for privilege in privileges.split(","):
            if privilege.strip() not in READ_ONLY_PRIVILEGES:
                excess.add(privilege.strip())
    return sorted(excess)


def gate6_least_privilege(root: Path):
    files = sorted((root / "supabase/revenue/migrations").glob("*revenue_reporter*.sql"))
    if not files:
        return "FAIL", "no revenue_reporter migration"
    text = "\n".join(path.read_text(encoding="utf-8") for path in files).lower()
    required = {
        "create role revenue_reporter": "role definition",
        "security definer": "security definer RPC",
        "search_path": "pinned search_path",
        "grant execute": "execute grant",
        "revoke all on function": "function revoke",
    }
    missing = [label for token, label in required.items() if token not in text]
    if missing:
        return "FAIL", f"missing: {', '.join(missing)}"
    excess = _reporter_excess_grants(text)
    if excess:
        return "FAIL", f"revenue_reporter has more than read access: {', '.join(excess)}"
    return "PASS", f"{len(files)} migration(s) define a read-only reporter"


def gate7_export(root: Path):
    directory = root / "reports/evidence"
    manifests = sorted(directory.glob("revenue_export_*.json")) if directory.exists() else []
    if not manifests:
        return "FAIL", "no revenue export manifest"
    manifest_path = manifests[-1]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for key in ("exported_at", "source_project_ref", "row_count", "sha256"):
        if key not in manifest:
            return "FAIL", f"manifest missing {key}"
    if not isinstance(manifest["row_count"], int) or manifest["row_count"] < 0:
        return "FAIL", "row_count is not a non-negative integer"
    export_path = directory / manifest.get("file", manifest_path.with_suffix(".csv").name)
    if not export_path.exists():
        return "FAIL", f"export file {export_path.name} missing"
    digest = hashlib.sha256(export_path.read_bytes()).hexdigest()
    if digest != manifest["sha256"]:
        return "FAIL", "SHA-256 does not match the export file"
    exported = datetime.fromisoformat(manifest["exported_at"].replace("Z", "+00:00"))
    age = (datetime.now(timezone.utc) - exported).days
    if age > 7:
        return "FAIL", f"export is {age} days old (max 7)"
    return "PASS", (
        f"{export_path.name}: {manifest['row_count']} rows, SHA-256 verified, "
        f"exported {manifest['exported_at']}"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="owner/repo")
    parser.add_argument("--json", action="store_true", help="emit JSON only")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    checks = [
        ("G1", "Incident ownership", lambda: gate1_control_owner(root)),
        ("G2", "Action record", lambda: gate2_action_record(args.repo)),
        ("G3", "Merge protection", lambda: gate3_merge_protection(root, args.repo)),
        ("G4", "Independent review", lambda: gate4_independent_review(root, args.repo)),
        ("G5", "Revenue project ownership", lambda: gate5_revenue_ownership(root)),
        ("G6", "Least-privilege reporting", lambda: gate6_least_privilege(root)),
        ("G7", "Export validation", lambda: gate7_export(root)),
    ]
    results = []
    for gate_id, name, check in checks:
        try:
            status, detail = check()
        except Exception as exc:  # fail closed on any verifier error
            status, detail = "ERROR", f"{type(exc).__name__}: {exc}"
        results.append({"gate": gate_id, "name": name, "status": status, "detail": detail})

    passed = sum(1 for item in results if item["status"] == "PASS")
    exceptions = sum(1 for item in results if item["status"] == "EXCEPTION")
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repo": args.repo,
        "passed": passed,
        "exceptions": exceptions,
        "total": len(results),
        "gates": results,
    }
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(f"Gate scorecard {passed}/{len(results)} passed, {exceptions} exception(s)")
        print("-" * 78)
        for item in results:
            print(f"{item['gate']}  {item['status']:<9} {item['name']:<30} {item['detail']}")
        print("-" * 78)
        print("PASS requires all seven gates. EXCEPTION is amber and does not count.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
