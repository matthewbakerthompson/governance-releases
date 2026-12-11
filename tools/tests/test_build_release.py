"""The generator: it reads the governance repository and writes the agent pack."""

import json
import os
import re
import subprocess
import sys
from collections import Counter
from functools import cache

from sources import AGM, AM, DSP, needs_sources

from build_release import (
    build, find_record, parse_principle, parse_standard, pattern_checks, pattern_standards, resolve_records, write_zip,
)

pytestmark = needs_sources
DATE = "2026-12-11"


@cache
def records() -> tuple:
    return tuple(resolve_records(AGM, DSP, DATE))


def unresolved(text: str) -> bool:
    """A placeholder left outside fenced code. Code samples (dbt's Jinja, say) keep their braces."""
    return "{{" in re.sub(r"```.*?```", "", text, flags=re.S)


def by_id(record_id: str) -> dict:
    return next(r for r in records() if r["id"] == record_id)


# --- reading records --------------------------------------------------------------------

def test_parse_standard_reads_requirements():
    s = parse_standard(find_record(AGM, "standards", "INT-01"))
    assert s["id"] == "INT-01" and s["title"] == "Interfaces must be inventoried and owned"
    assert s["requirements"][0] == {"key": "R01", "obligation": "must", "text": s["requirements"][0]["text"]}
    assert s["requirements"][0]["text"].startswith("Every interface must be recorded")
    assert [r["key"] for r in s["requirements"]] == ["R01", "R02"]
    assert s["derived_principles"] == ["BSA-04", "SRC-03"]
    assert s["evidence_types"] == ["ReferenceId"]


def test_parse_principle_reads_id_and_title():
    assert parse_principle(find_record(AGM, "principles", "BSA-04")) == {
        "id": "BSA-04", "title": "Align architecture to how the organization operates"}


def test_find_record_refuses_an_unknown_id():
    try:
        find_record(AGM, "standards", "INT-99")
    except FileNotFoundError:
        return
    raise AssertionError("expected FileNotFoundError")


def test_resolve_records_covers_the_whole_body():
    assert Counter(r["kind"] for r in records()) == {"pattern": 26, "standard": 127, "principle": 27}
    assert [r["id"] for r in records() if unresolved(r["text"])] == []
    assert unresolved("x {{chunk:a.b.v1}} y") and not unresolved("```sql\n{{ source('a', 'b') }}\n```")


def test_resolved_standard_keeps_its_frontmatter():
    int01 = by_id("INT-01")
    assert int01["path"] == "standards/integration/INT-01_interfaces_must_be_inventoried_and_owned.v1.md"
    assert int01["text"].startswith("---\nstandard_id: INT-01\n")
    assert "- R01 (must): Every interface must be recorded" in int01["text"]


def test_pattern_checks_lists_fifteen_checks():
    checks = pattern_checks(by_id("PAT-001")["text"])
    assert [c["id"].split(".")[-1] for c in checks] == [f"C{n:02d}" for n in range(1, 16)]
    c08 = checks[7]
    assert c08["standards"] == ["SEC-01", "INT-03"] and c08["checkpoints"] == ["pr", "build"]
    assert c08["rules"] == ["routes_require_dependency", "conformance"]
    assert checks[13]["applies_when"] == "context.service_tier in ['Tier 1', 'Tier 2']"


def test_pattern_checks_is_empty_without_a_verification_block():
    assert pattern_checks(by_id("PAT-009")["text"]) == []


def test_pattern_standards_reads_the_satisfies_list():
    assert sorted(pattern_standards(by_id("PAT-001")["text"])) == sorted(
        ["INT-01", "INT-02", "INT-03", "INT-04", "INT-05", "INT-06", "INT-07", "INT-08", "INT-11", "APP-06", "SEC-01"])


# --- the pack ---------------------------------------------------------------------------

def test_build_writes_the_layout(tmp_path):
    manifest = build(AGM, AM, DSP, tmp_path, DATE)
    agent = tmp_path / "agent"
    for rel in ["patterns/PAT-001_standard_api_integration.v1.md", "patterns/checks/PAT-001/pattern-application.schema.json",
                "patterns/PAT-001/checks.json", "patterns/PAT-001/standards.json", "requirements.json",
                "AGENTS.governance.md", "manifest.json", "catalog/catalog.yaml", manifest["checker"]["wheel"],
                "LICENSE", "NOTICE.md"]:
        assert (agent / rel).is_file(), rel
    assert manifest["resolver"] == "docs-studio-publish" and len(manifest["source"]["commit"]) == 40
    assert manifest["release"] == "v1.0.0" and len(manifest["checker"]["commit"]) == 40
    assert (agent / "standards/integration/INT-01_interfaces_must_be_inventoried_and_owned.v1.md").is_file()
    assert len(manifest["records"]) == 180 and (agent / "patterns/PAT-009/standards.json").is_file()
    assert not (agent / "patterns/PAT-009/checks.json").exists()


def test_requirements_name_their_patterns_and_checks(tmp_path):
    build(AGM, AM, DSP, tmp_path, DATE)
    reqs = {r["id"]: r for r in json.loads((tmp_path / "agent/requirements.json").read_text(encoding="utf-8"))}
    assert reqs["INT-01.R01"]["obligation"] == "must" and "PAT-001" in reqs["INT-01.R01"]["patterns"]
    assert "PAT-001.C01" in reqs["INT-01.R01"]["checks"] and "PAT-001.C12" not in reqs["INT-01.R01"]["checks"]


def test_zip_is_deterministic(tmp_path):
    build(AGM, AM, DSP, tmp_path, DATE)
    assert write_zip(tmp_path / "agent", tmp_path / "a.zip") == write_zip(tmp_path / "agent", tmp_path / "b.zip")


def checker_statuses(repo, agent, out):
    """Runs AM's checker in a subprocess (PYTHONPATH=AM/tools) and returns {"C01": status, ...}."""
    result = subprocess.run([sys.executable, "-m", "pattern_verify", "run", "--repo", str(repo),
                             "--patterns-dir", str(agent / "patterns"), "--catalog-dir", str(agent / "catalog"),
                             "--stage", "pr", "--as-of", DATE, "--out", str(out)],
                            env={**os.environ, "PYTHONPATH": str(AM / "tools")}, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr[-2000:]
    [pattern] = json.loads((out / "results.json").read_text(encoding="utf-8"))["patterns"]
    return {c["id"].split(".")[-1]: c["status"] for c in pattern["checks"]}


def test_kit_example_passes_with_the_generated_pack(tmp_path):
    build(AGM, AM, DSP, tmp_path, DATE)
    statuses = checker_statuses(AM / "examples/pattern-kits/pat-001/dispute-status-api", tmp_path / "agent", tmp_path / "out")
    assert statuses.pop("C06") == "NOT_DUE" and set(statuses.values()) == {"PASS"}
