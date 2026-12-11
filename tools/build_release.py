"""Builds the agent pack from the governance repository's released body.

The governance repository is private, so this runs locally against a checkout of it at a
pinned commit. The output, release/agent/, is committed and published as agent-pack.zip.
It holds every pattern, standard and principle, resolved, and every check pack; nothing
else from the governance repository.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

KINDS = ("pattern", "standard", "principle")
CATALOG_ENTITIES = (("Group", "card-servicing"), ("System", "payment-processing-platform"), ("System", "mobile-banking-app"))
TEMPLATES = Path(__file__).resolve().parent / "templates"
REPO = Path(__file__).resolve().parent.parent      # LICENSE and NOTICE.md travel with the governance text
REQUIREMENT_RE = re.compile(r"^- (R\d{2}) \((must|should|may)\): (.+?)\s*$")
FRONTMATTER_RE = re.compile(r"^---\n.*?\n---\n", re.S)


def find_record(agm: Path, folder: str, record_id: str) -> Path:
    """The one markdown file for a record id, such as standards/integration/INT-01_....v1.md."""
    matches = sorted((Path(agm) / folder).rglob(f"{record_id}_*.md"))
    if not matches:
        raise FileNotFoundError(f"no record {record_id} under {folder}/")
    if len(matches) > 1:
        raise ValueError(f"{record_id} matches {len(matches)} files under {folder}/")
    return matches[0]


def _frontmatter(text: str) -> dict:
    match = FRONTMATTER_RE.match(text)
    return yaml.safe_load(match.group(0).strip("-\n")) if match else {}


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


def resolve_records(agm: Path, dsp: Path, date: str) -> list[dict]:
    """Every pattern, standard and principle: its source frontmatter, then its body resolved by
    docs-studio-publish's own resolver (chunks and variables filled)."""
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
    resolver = Resolver(config, date, relation_values(corpus))
    out = []
    for kind in KINDS:
        for record in corpus.of(kind):
            source = Path(record.source).read_text(encoding="utf-8")
            match = FRONTMATTER_RE.match(source)
            body = resolver.resolve(record).text
            out.append({"kind": kind, "id": record.id, "path": Path(record.path).as_posix(),
                        "text": (match.group(0) if match else "") + body.lstrip("\n")})
    return out


def pattern_standards(pattern_text: str) -> list[str]:
    """The standards a pattern satisfies, read the way the checker reads them (checkpack.load)."""
    satisfies = re.search(
        r"\*\*Satisfies standards \(IDs\)\*\*(.*?)(\n\*\*Derived from principles|\n---|\n## )", pattern_text, re.S,
    )
    return list(dict.fromkeys(re.findall(r"`([A-Z]{2,6}-\d{2})`", satisfies.group(1) if satisfies else "")))


def pattern_checks(pattern_text: str) -> list[dict]:
    """The checks in the pattern's section 7 `verification` block, without the rule parameters;
    empty for a pattern that has no block."""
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
    return []


def _sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _commit(repo: Path) -> str:
    return subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8", newline="\n")


def _json(path: Path, data) -> None:
    _write(path, json.dumps(data, indent=2, ensure_ascii=False))


def build_wheel(am: Path, dest: Path) -> Path:
    """The checker as a wheel, built from ArchitectureMethod tools/pattern_verify."""
    source = Path(am) / "tools" / "pattern_verify"
    version = re.search(r'__version__ = "([^"]+)"', (source / "__init__.py").read_text(encoding="utf-8")).group(1)
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as staging:
        shutil.copytree(source, Path(staging) / "pattern_verify", ignore=shutil.ignore_patterns("__pycache__", "ci"))
        (Path(staging) / "pyproject.toml").write_text(
            "[build-system]\nrequires = [\"setuptools>=69\"]\nbuild-backend = \"setuptools.build_meta\"\n\n"
            f"[project]\nname = \"pattern-verify\"\nversion = \"{version}\"\n"
            "description = \"Runs the checks of every pattern granted to a repository.\"\n"
            "requires-python = \">=3.11\"\n"
            "dependencies = [\"pyyaml>=6\", \"jsonschema>=4\", \"httpx>=0.27\", \"jinja2>=3\"]\n\n"
            "[tool.setuptools]\npackages = [\"pattern_verify\"]\n",
            encoding="utf-8",
        )
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "-q", "-w", str(dest), staging],
                       check=True, env={**os.environ, "SOURCE_DATE_EPOCH": "1765411200"})
    return dest / f"pattern_verify-{version}-py3-none-any.whl"


def write_zip(src: Path, dest: Path) -> str:
    """agent-pack.zip: entries under agent/, sorted, fixed time and mode, so it is reproducible."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w") as archive:
        for path in sorted(p for p in Path(src).rglob("*") if p.is_file()):
            info = zipfile.ZipInfo("agent/" + path.relative_to(src).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return _sha256(dest)


def _catalog(am: Path) -> str:
    """The three entities the PAT-001 example names, without annotations it does not need."""
    docs = [d for d in yaml.safe_load_all((Path(am) / "examples/pattern-kits/catalog/catalog.yaml").read_text(encoding="utf-8")) if d]
    keep = []
    for kind, name in CATALOG_ENTITIES:
        doc = next(d for d in docs if d.get("kind") == kind and d["metadata"]["name"] == name)
        doc = {**doc, "metadata": {k: v for k, v in doc["metadata"].items() if k != "annotations"}}
        keep.append(yaml.safe_dump(doc, sort_keys=False))
    header = "# A stand-in software catalog: the team and the two systems the PAT-001 example names.\n"
    return header + "---\n".join(keep)


def _version(record: dict) -> str:
    if record["kind"] == "pattern":
        match = re.search(r"\*\*Version\*\*:\s*`?v?([\d.]+)`?", record["text"])
        return match.group(1) if match else ""
    return str(_frontmatter(record["text"]).get("version", "")).removeprefix("v")


def build(agm: Path, am: Path, dsp: Path, out: Path, date: str, release: str = "v1.0.0") -> dict:
    agm, am, dsp, out = Path(agm), Path(am), Path(dsp), Path(out)
    agent = out / "agent"
    if agent.exists():
        shutil.rmtree(agent)

    records = resolve_records(agm, dsp, date)
    for record in records:
        _write(agent / record["path"], record["text"])
    shutil.copytree(agm / "patterns" / "checks", agent / "patterns" / "checks", ignore=shutil.ignore_patterns("__pycache__"))

    principles = {r["id"]: parse_principle(agent / r["path"]) for r in records if r["kind"] == "principle"}
    standards = {}
    for r in records:
        if r["kind"] == "standard":
            s = parse_standard(agent / r["path"])
            s["derived_principles"] = [principles.get(p, {"id": p, "title": ""}) for p in s["derived_principles"]]
            standards[s["id"]] = s

    satisfied_by: dict[str, list[str]] = {}
    evidenced_by: dict[str, list[str]] = {}
    for r in (r for r in records if r["kind"] == "pattern"):
        checks = pattern_checks(r["text"])
        named = pattern_standards(r["text"])
        if checks:
            _json(agent / "patterns" / r["id"] / "checks.json", checks)
        _json(agent / "patterns" / r["id"] / "standards.json", [standards[s] for s in named if s in standards])
        for sid in named:
            satisfied_by.setdefault(sid, []).append(r["id"])
        for check in checks:
            for sid in check["standards"]:
                evidenced_by.setdefault(sid, []).append(check["id"])
    _json(agent / "requirements.json", [
        {"id": f"{s['id']}.{q['key']}", "standard": s["id"], "key": q["key"], "obligation": q["obligation"], "text": q["text"],
         "patterns": satisfied_by.get(s["id"], []), "checks": evidenced_by.get(s["id"], [])}
        for s in standards.values() for q in s["requirements"]
    ])

    shutil.copyfile(TEMPLATES / "AGENTS.governance.md", agent / "AGENTS.governance.md")
    for name in ("LICENSE", "NOTICE.md"):
        shutil.copyfile(REPO / name, agent / name)
    _write(agent / "catalog" / "catalog.yaml", _catalog(am))
    wheel = build_wheel(am, agent / "tools")

    record_files = {r["path"] for r in records}
    wheel_rel = wheel.relative_to(agent).as_posix()
    manifest = {
        "release": release,
        "generated": date,
        "source": {"repository": "architecture-governance-method", "commit": _commit(agm)},
        "checker": {"source": "ArchitectureMethod tools/pattern_verify", "commit": _commit(am),
                    "version": wheel.name.split("-")[1], "wheel": wheel_rel, "sha256": _sha256(wheel)},
        "resolver": "docs-studio-publish",
        "records": [{"kind": r["kind"], "id": r["id"], "version": _version(r), "file": r["path"],
                     "sha256": _sha256(agent / r["path"])} for r in records],
        "files": {
            p.relative_to(agent).as_posix(): _sha256(p)
            for p in sorted(agent.rglob("*"))
            if p.is_file() and p.relative_to(agent).as_posix() not in record_files | {wheel_rel, "manifest.json"}
        },
    }
    _json(agent / "manifest.json", manifest)
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the agent pack from the governance repository's released body.")
    parser.add_argument("--agm", required=True, type=Path, help="checkout of the governance repository")
    parser.add_argument("--am", required=True, type=Path, help="checkout of ArchitectureMethod, for the checker")
    parser.add_argument("--dsp", required=True, type=Path, help="checkout of docs-studio-publish, for its resolver")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--date", required=True)
    parser.add_argument("--release", default="v1.0.0")
    parser.add_argument("--zip", type=Path)
    args = parser.parse_args(argv)
    build(args.agm, args.am, args.dsp, args.out, args.date, args.release)
    if args.zip:
        print(write_zip(args.out / "agent", args.zip))
    return 0


if __name__ == "__main__":
    sys.exit(main())
