"""Gate verifier: branch targeting, reviewer permissions, reporter grants."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

_PATH = Path(__file__).resolve().parents[1] / "reports/analysis/assets/verify_gates.py"
_SPEC = importlib.util.spec_from_file_location("verify_gates", _PATH)
gates = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(gates)


@pytest.mark.parametrize(
    "include,exclude,expected",
    [
        (["~DEFAULT_BRANCH"], [], True),
        (["~ALL"], [], True),
        (["refs/heads/main"], [], True),
        (["refs/heads/m*"], [], True),
        (["refs/heads/**/*"], [], True),
        (["refs/heads/release/*"], [], False),
        ([], [], False),
        (["~ALL"], ["~DEFAULT_BRANCH"], False),
        (["~ALL"], ["refs/heads/main"], False),
        (["~ALL"], ["refs/heads/ma[ij]n"], False),
        (["~ALL"], ["refs/heads/dev"], True),
    ],
)
def test_protects_default(include, exclude, expected):
    ruleset = {"conditions": {"ref_name": {"include": include, "exclude": exclude}}}
    assert gates._protects_default(ruleset, "main") is expected


def _person(login, **permissions):
    return {"login": login, "type": "User", "permissions": permissions}


@pytest.mark.parametrize(
    "second,expected",
    [
        (_person("reader", pull=True, push=False), "FAIL"),
        (_person("writer", pull=True, push=True), "PASS"),
        ({"login": "ci[bot]", "type": "Bot", "permissions": {"push": True}}, "FAIL"),
    ],
)
def test_gate4_needs_write_access(monkeypatch, tmp_path, second, expected):
    people = [_person("owner", admin=True, push=True), second]
    monkeypatch.setattr(gates, "gh_json", lambda path, repo: (people, None))
    assert gates.gate4_independent_review(tmp_path, "o/r")[0] == expected


@pytest.mark.parametrize(
    "sql,expected",
    [
        ("grant select on t to revenue_reporter;", []),
        ("grant execute on function f(int) to revenue_reporter;", []),
        ("GRANT SELECT, INSERT ON t TO revenue_reporter;", ["insert"]),
        ("grant select, update (a, b) on t to other, revenue_reporter;", ["update"]),
        ("grant all privileges on t to revenue_reporter;", ["all privileges"]),
        ("grant pg_write_all_data to revenue_reporter;", ["pg_write_all_data"]),
        ("-- grant insert on t to revenue_reporter;\ngrant insert on t to admin;", []),
    ],
)
def test_reporter_excess_grants(sql, expected):
    assert gates._reporter_excess_grants(sql) == expected
