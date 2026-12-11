"""The generator: it reads the governance repository and writes the agent pack."""

from conftest import AGM, DSP, needs_sources

from build_sample import find_record, parse_principle, parse_standard, pattern_checks, resolve_pattern

pytestmark = needs_sources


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


def test_resolved_pattern_has_no_tokens_and_keeps_the_check_pack():
    text = resolve_pattern(AGM, DSP, "PAT-001", "2026-12-11")
    assert "{{" not in text and "verification:" in text and "**Version**" in text


def test_pattern_checks_lists_fifteen_checks():
    checks = pattern_checks(resolve_pattern(AGM, DSP, "PAT-001", "2026-12-11"))
    assert [c["id"].split(".")[-1] for c in checks] == [f"C{n:02d}" for n in range(1, 16)]
    c08 = checks[7]
    assert c08["standards"] == ["SEC-01", "INT-03"] and c08["checkpoints"] == ["pr", "build"]
    assert c08["rules"] == ["routes_require_dependency", "conformance"]
    assert checks[13]["applies_when"] == "context.service_tier in ['Tier 1', 'Tier 2']"
