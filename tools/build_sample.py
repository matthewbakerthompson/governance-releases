"""Builds the sample agent pack from the governance repository.

The governance repository is private, so this runs locally against a checkout of it at a
pinned commit. The output, release/agent/, is committed and published as agent-pack.zip.
"""

import re
import sys
from pathlib import Path

import yaml

STANDARDS = ("INT-01", "INT-02", "INT-03", "INT-04", "INT-05", "INT-06", "INT-07", "INT-08", "INT-11", "APP-06", "SEC-01")
PATTERN_ID = "PAT-001"
REQUIREMENT_RE = re.compile(r"^- (R\d{2}) \((must|should|may)\): (.+?)\s*$")


def find_record(agm: Path, folder: str, record_id: str) -> Path:
    """The one markdown file for a record id, such as standards/integration/INT-01_....v1.md."""
    matches = sorted((Path(agm) / folder).rglob(f"{record_id}_*.md"))
    if not matches:
        raise FileNotFoundError(f"no record {record_id} under {folder}/")
    if len(matches) > 1:
        raise ValueError(f"{record_id} matches {len(matches)} files under {folder}/")
    return matches[0]


def _frontmatter(text: str) -> dict:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) if match else {}


def parse_standard(path: Path) -> dict:
    text = Path(path).read_text(encoding="utf-8")
    meta = _frontmatter(text)
    requirements = [
        {"key": m.group(1), "obligation": m.group(2), "text": m.group(3)}
        for m in map(REQUIREMENT_RE.match, text.splitlines()) if m
    ]
    return {
        "id": meta["standard_id"],
        "title": meta["title"],
        "derived_principles": list(meta.get("derived_principles") or []),
        "evidence_types": list(meta.get("evidence_types") or []),
        "requirements": requirements,
    }


def parse_principle(path: Path) -> dict:
    meta = _frontmatter(Path(path).read_text(encoding="utf-8"))
    return {"id": meta["principle_id"], "title": meta["title"]}


def resolve_pattern(agm: Path, dsp: Path, pattern_id: str, date: str) -> str:
    """The pattern with its chunks and variables filled, by docs-studio-publish's own resolver."""
    sys.path.insert(0, str(dsp))
    try:
        from docs_studio_publish.governance.config import load_config
        from docs_studio_publish.governance.content import read_corpus
        from docs_studio_publish.governance.singlesource import Resolver, relation_values
    except ImportError as exc:
        raise SystemExit(f"docs-studio-publish not importable from {dsp}: {exc}") from exc
    finally:
        sys.path.remove(str(dsp))
    config = load_config(Path(agm))
    corpus = read_corpus(config)
    record = corpus.get(pattern_id)
    if record is None:
        raise FileNotFoundError(f"no record {pattern_id} in {agm}")
    return Resolver(config, date, relation_values(corpus)).resolve(record).text


def pattern_checks(pattern_text: str) -> list[dict]:
    """The checks in the pattern's section 7 `verification` block, without the rule parameters."""
    for block in re.findall(r"```yaml\n(.*?)```", pattern_text, re.S):
        data = yaml.safe_load(block)
        if isinstance(data, dict) and "verification" in data:
            return [
                {
                    "id": c["id"], "title": c["title"], "standards": c.get("standards", []), "level": c.get("level", ""),
                    "checkpoints": c.get("checkpoints", []), "applies_when": c.get("applies_when"),
                    "source_rule": c.get("source_rule", ""), "rules": [r["type"] for r in c.get("rules", [])],
                }
                for c in data["verification"].get("checks", [])
            ]
    raise ValueError("the pattern has no fenced `verification` block")
