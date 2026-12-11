"""The committed release: what it holds and what it must never hold. Runs anywhere."""

import hashlib
import json
import re

from sources import AGENT, RELEASE

CHECKER = ("python -m pattern_verify run --repo . --patterns-dir .governance/agent/patterns "
           "--catalog-dir .governance/agent/catalog --stage pr --mode warn --out pattern-verify-out")
TOP_LEVEL = {"patterns", "standards", "principles", "catalog", "tools", "requirements.json", "AGENTS.governance.md",
             "manifest.json", "LICENSE", "NOTICE.md"}


def manifest() -> dict:
    return json.loads((AGENT / "manifest.json").read_text(encoding="utf-8"))


def test_release_holds_the_whole_body_and_nothing_else():
    m = manifest()
    released = {p.relative_to(AGENT).as_posix() for d in ("patterns", "standards", "principles") for p in (AGENT / d).rglob("*.md")}
    assert released == {r["file"] for r in m["records"]}
    assert {p.name for p in AGENT.iterdir()} <= TOP_LEVEL
    left = [r["file"] for r in m["records"] if "{{" in re.sub(r"```.*?```", "", (AGENT / r["file"]).read_text(encoding="utf-8"), flags=re.S)]
    assert left == []   # braces inside fenced code samples are content, not placeholders


def test_release_has_no_branding():
    for path in RELEASE.rglob("*"):
        if path.is_file() and path.suffix != ".whl":
            assert not re.search(r"archport", path.read_text(encoding="utf-8"), re.I), path


def test_manifest_digests_match_files():
    m = manifest()
    entries = m["files"] | {r["file"]: r["sha256"] for r in m["records"]} | {m["checker"]["wheel"]: m["checker"]["sha256"]}
    for rel, digest in entries.items():
        assert hashlib.sha256((AGENT / rel).read_bytes()).hexdigest() == digest, rel


def test_agent_instructions_name_the_checker_and_the_rules():
    text = (AGENT / "AGENTS.governance.md").read_text(encoding="utf-8")
    assert CHECKER in text
    for needle in [".architecture/grants/", ".architecture/pattern-application.yaml", "config/integration.yaml",
                   ".governance/agent/requirements.json", "pull request", "pattern-verify-out/", "covers PAT-001 only",
                   "commit message"]:
        assert needle in text, needle


def test_licence_and_notice_travel_with_the_text():
    assert (AGENT / "LICENSE").read_text(encoding="utf-8") == (RELEASE.parent / "LICENSE").read_text(encoding="utf-8")
    assert (AGENT / "NOTICE.md").read_text(encoding="utf-8") == (RELEASE.parent / "NOTICE.md").read_text(encoding="utf-8")
