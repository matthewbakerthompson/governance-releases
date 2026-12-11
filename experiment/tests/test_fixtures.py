"""The files apply-grant writes before the agent starts: claim, grant, catalog entry, identifiers."""

import json
import subprocess
import sys

import pytest
import yaml

from conftest import AGENT, FIXTURES, KIT, copy_tree

FILES = [".architecture/pattern-application.yaml", ".architecture/grants/GRANT-2026-0211.yaml",
         "catalog-info.yaml", "config/integration.yaml"]


def verify_fixture_repo(repo) -> dict:
    """The fixtures plus the kit's reference code, checked by the released checker against the release."""
    copy_tree(FIXTURES, repo)
    copy_tree(KIT / "src", repo / "src")
    out = repo / "pattern-verify-out"
    result = subprocess.run([sys.executable, "-m", "pattern_verify", "run", "--repo", str(repo),
                             "--patterns-dir", str(AGENT / "patterns"), "--catalog-dir", str(AGENT / "catalog"),
                             "--stage", "pr", "--as-of", "2026-12-11", "--out", str(out)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr[-2000:]
    [pattern] = json.loads((out / "results.json").read_text(encoding="utf-8"))["patterns"]
    return {"grant": pattern["grant"], "checks": {c["id"]: c["status"] for c in pattern["checks"]}}


def test_fixtures_exist():
    for rel in FILES:
        assert (FIXTURES / rel).is_file(), rel


@pytest.mark.skipif(not KIT.is_dir(), reason="needs the PAT-001 kit's reference code from ArchitectureMethod")
def test_fixtures_give_a_valid_grant_and_tier_2(tmp_path):
    report = verify_fixture_repo(tmp_path)
    assert report["grant"]["status"] == "VALID", report["grant"]["problems"]
    assert report["checks"]["PAT-001.C14"] != "NA"   # Tier 2 makes C14 and C15 apply
    assert report["checks"]["PAT-001.C15"] != "NA"


def test_config_names_identifiers_only():
    config = yaml.safe_load((FIXTURES / "config/integration.yaml").read_text(encoding="utf-8"))
    assert set(config) == {"stack", "interface_id", "app_entrypoint", "code_root", "auth"}
    assert config["auth"] == {"dependency": "app.integration.auth:verify_token"}


def test_fixture_links_are_fictional():
    claim = (FIXTURES / ".architecture/pattern-application.yaml").read_text(encoding="utf-8")
    hosts = {h for h in __import__("re").findall(r"https://([^/\"]+)", claim)}
    assert hosts and all(h.endswith("example.com") or h.endswith(".example") for h in hosts), hosts
