"""Grades both arms' pull requests the same way.

For each run it checks out the pull request's head, copies in the files governance issued to
the governed arm (for the arm without governance only, and never over a file the pull
request already has), installs the pull request's own requirements, and runs the checker from
the pinned release at stage `pr` in warn mode. What the agent did wrong scores as
it is; a run with no pull request scores zero. When grading itself fails (a clone, or the
checker's own install), the run is marked "not graded", the summary says it is incomplete,
and the exit code is 1. A failed run never stops the others.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path

import yaml

ALL_CHECKS = tuple(f"C{n:02d}" for n in range(1, 16))
CODE_CHECKS = ("C04", "C07", "C08", "C09", "C10", "C11", "C12", "C14", "C15")
NOT_COUNTED = {"NOT_DUE", "NA"}
NOMINAL = {"all": 14, "code": 9}       # due at stage pr for a Tier 2 service: every check but C06
ARM_NAMES = {"bare": "Arm without governance", "governed": "Governed arm"}
SHORT = {"PASS": "Pass", "FAIL": "Fail", "SKIPPED": "Skipped", "ERROR": "Error", "NA": "N/A", "NOT_DUE": "Not due"}


IDENTIFIERS = ("stack", "interface_id", "app_entrypoint", "code_root", "auth.dependency")


@dataclass
class Run:
    run: int
    arm: str
    repo: str
    pr: int | None
    reason: str = ""        # why a run has no pull request


def load_runs(path: Path) -> tuple[str, str, list[Run], dict]:
    """The owner, the as-of day, the runs, and the record of reruns and hand-opened pull requests."""
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    runs = [Run(int(r["run"]), r["arm"], r["repo"], r.get("pr"), str(r.get("reason") or "")) for r in data.get("runs") or []]
    record = {"reruns": data.get("reruns") or [], "manual_prs": data.get("manual_prs") or []}
    return data["owner"], str(data.get("as_of") or ""), runs, record


def scores(checks: dict[str, str]) -> dict[str, str]:
    """Passes over the checks that ran: all of them, and the code checks only."""
    if not checks:
        return {"all": f"0/{NOMINAL['all']}", "code": f"0/{NOMINAL['code']}"}
    counted = {c: s for c, s in checks.items() if s not in NOT_COUNTED}
    code = {c: s for c, s in counted.items() if c in CODE_CHECKS}
    passed = lambda group: sum(s == "PASS" for s in group.values())  # noqa: E731
    return {"all": f"{passed(counted)}/{len(counted)}", "code": f"{passed(code)}/{len(code)}"}


def apply_fixtures(checkout: Path, fixtures: Path) -> dict:
    """Copies each fixture the pull request does not already have. Never overwrites."""
    copied, kept = [], []
    for source in sorted(p for p in Path(fixtures).rglob("*") if p.is_file()):
        rel = source.relative_to(fixtures).as_posix()
        target = Path(checkout) / rel
        if target.exists():
            kept.append(rel)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        copied.append(rel)
    return {"copied": copied, "kept": kept}


def _identifiers(config: dict) -> dict:
    return {key: (config.get("auth") or {}).get("dependency") if key == "auth.dependency" else config.get(key)
            for key in IDENTIFIERS}


def governance_changes(checkout: Path, fixtures: Path) -> list[str]:
    """What a pull request changed among the files governance issued. Adding settings to
    config/integration.yaml is the team's job; changing its identifiers is not."""
    changes = []
    for source in sorted(p for p in Path(fixtures).rglob("*") if p.is_file()):
        rel = source.relative_to(fixtures).as_posix()
        target = Path(checkout) / rel
        if not target.is_file():
            changes.append(f"{rel} (deleted)")
        elif rel == "config/integration.yaml":
            mine = yaml.safe_load(target.read_text(encoding="utf-8")) or {}
            if _identifiers(mine) != _identifiers(yaml.safe_load(source.read_text(encoding="utf-8"))):
                changes.append(f"{rel} identifiers")
        elif target.read_text(encoding="utf-8").replace("\r\n", "\n") != source.read_text(encoding="utf-8"):
            changes.append(rel)
    return changes


def venv_python(venv: Path) -> Path:
    return Path(venv) / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _tail(result) -> str:
    return ((result.stdout or "") + (result.stderr or ""))[-2000:]


def install(checkout: Path, venv: Path, wheel: Path, runner=subprocess.run) -> dict:
    """A fresh environment per run: the checker, then the pull request's own requirements.
    Reports the step that failed: `venv` or `checker` is a grading failure, `requirements`
    is the pull request's."""
    python = venv_python(venv)
    steps = [("venv", [sys.executable, "-m", "venv", str(venv)]),
             ("checker", [str(python), "-m", "pip", "install", "-q", str(wheel)])]
    requirements = Path(checkout) / "requirements.txt"
    if requirements.is_file():
        steps.append(("requirements", [str(python), "-m", "pip", "install", "-q", "-r", str(requirements)]))
    for name, cmd in steps:
        result = runner(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            return {"ok": False, "step": name, "tail": _tail(result), "python": str(python)}
    return {"ok": True, "step": None, "tail": "", "python": str(python)}


def run_checker(checkout: Path, python: Path, pack: Path, out: Path, as_of: str, runner=subprocess.run) -> dict:
    cmd = [str(python), "-m", "pattern_verify", "run", "--repo", str(checkout),
           "--patterns-dir", str(Path(pack) / "patterns"), "--catalog-dir", str(Path(pack) / "catalog"),
           "--stage", "pr", "--mode", "warn", "--out", str(out)]
    if as_of:
        cmd += ["--as-of", as_of]
    result = runner(cmd, capture_output=True, text=True)
    results = Path(out) / "results.json"
    if not results.is_file():
        return {"status": "crashed", "tail": _tail(result)}
    patterns = json.loads(results.read_text(encoding="utf-8")).get("patterns") or []
    if not patterns:
        return {"status": "crashed", "tail": "results.json lists no pattern"}
    pattern = patterns[0]
    return {"status": "ok", "grant": pattern["grant"]["status"],
            "checks": {c["id"].split(".")[-1]: c["status"] for c in pattern["checks"]}}


def clone_pr(run: Run, owner: str, dest: Path) -> str:
    """The pull request's head, checked out at `dest`. Returns its commit id."""
    def git(*args):
        return subprocess.run(["git", "-C", str(dest), *args], capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(["gh", "repo", "clone", f"{owner}/{run.repo}", str(dest), "--", "-q"], capture_output=True, text=True, check=True)
    git("fetch", "-q", "origin", f"pull/{run.pr}/head")
    git("checkout", "-q", "FETCH_HEAD")
    return git("rev-parse", "HEAD")


def wheel_in(pack: Path) -> Path:
    wheels = sorted((Path(pack) / "tools").glob("pattern_verify-*.whl"))
    if not wheels:
        raise FileNotFoundError(f"no checker wheel in {pack}/tools")
    return wheels[-1]


def _force_remove(function, path, _exc) -> None:
    """rmtree's error handler: git writes pack files read-only, which Windows will not delete."""
    os.chmod(path, 0o666)
    function(path)


def grade_run(run: Run, owner: str, pack: Path, fixtures: Path, work: Path, as_of: str) -> dict:
    base = {"run": run.run, "arm": run.arm, "repo": run.repo, "pr": run.pr}
    if run.pr is None:
        return base | {"status": "no pull request", "reason": run.reason, "checks": {}, "scores": scores({})}
    folder = Path(work) / f"run-{run.run}-{run.arm}"
    if folder.exists():
        shutil.rmtree(folder, onexc=_force_remove)

    def not_graded(error: str) -> dict:
        return base | {"status": "grading error", "error": error, "checks": {}, "scores": None}
    try:
        head = clone_pr(run, owner, folder / "repo")
        if run.arm == "bare":
            placed, changed = apply_fixtures(folder / "repo", fixtures), []
        else:
            placed, changed = {"copied": [], "kept": []}, governance_changes(folder / "repo", fixtures)
        installed = install(folder / "repo", folder / "venv", wheel_in(pack))
        if not installed["ok"] and installed.get("step") != "requirements":
            return not_graded(f"could not install the checker ({installed.get('step')}): {installed.get('tail', '')[-300:]}")
        python = Path(installed.get("python") or venv_python(folder / "venv"))
        checker = run_checker(folder / "repo", python, pack, folder / "out", as_of)
    except Exception as exc:  # a grader failure, recorded; the next run goes ahead
        return not_graded(f"{type(exc).__name__}: {exc}")
    checks = checker.get("checks", {})
    return base | {"status": "graded" if checker["status"] == "ok" else "checker crashed", "head": head,
                   "fixtures": placed, "governance_changes": changed, "install": installed, "checker": checker,
                   "checks": checks, "scores": scores(checks)}


def exit_code(results: list[dict]) -> int:
    return 1 if any(r["status"] == "grading error" for r in results) else 0


def _fraction_sum(values: list[str]) -> str:
    p = sum(int(v.split("/")[0]) for v in values)
    d = sum(int(v.split("/")[1]) for v in values)
    return f"{p}/{d}"


def _voided(review: dict | None, result: dict) -> bool:
    return any(v.get("run") == result["run"] and v.get("arm") == result["arm"] for v in (review or {}).get("voided") or [])


def _hand(review: dict | None, result: dict) -> str:
    """The hand review's count of code checks met, or why there is none."""
    if result["status"] == "grading error":
        return "not graded"
    if result["status"] == "no pull request":
        return f"0/{len(CODE_CHECKS)}"
    entry = next((r for r in (review or {}).get("runs", []) if r["run"] == result["run"] and r["arm"] == result["arm"]), None)
    if entry is None:
        return "pending"
    return f"{sum(entry['checks'].get(c) == 'met' for c in CODE_CHECKS)}/{len(CODE_CHECKS)}"


def render_summary(results: list[dict], review: dict | None, record: dict | None = None) -> str:
    lines = ["# Results", "", "Stage `pr`, warn mode, no network checks. C06 is not due at `pr`.", ""]
    ungraded = [r for r in results if r["status"] == "grading error"]
    if ungraded:
        lines += [f"**Incomplete:** {len(ungraded)} run(s) could not be graded. Their rows read \"not graded\" "
                  "and are left out of the totals.", ""]
    heads = [f"Run {r['run']} ({'bare' if r['arm'] == 'bare' else 'governed'})" for r in results]
    lines += ["| Check | " + " | ".join(heads) + " |", "|---|" + "---|" * len(results)]
    lines.append("| Grant | " + " | ".join(str((r.get("checker") or {}).get("grant") or "—") for r in results) + " |")
    for check in ALL_CHECKS:
        cells = [SHORT.get(r["checks"].get(check), r["checks"].get(check, "—")) if r["checks"] else "—" for r in results]
        lines.append(f"| {check} | " + " | ".join(cells) + " |")

    for arm in ("bare", "governed"):
        mine = [r for r in results if r["arm"] == arm]
        lines += ["", f"## {ARM_NAMES[arm]}", "",
                  "| Run | Pull request | Checker: all checks that ran | Checker: code checks | Hand review: code checks met |",
                  "|---|---|---|---|---|"]
        for r in mine:
            pr = f"{r['repo']}#{r['pr']}" if r["pr"] else "no pull request"
            mark = " (voided)" if _voided(review, r) else ""
            if r["scores"] is None:
                lines.append(f"| {r['run']} | {pr} | not graded | not graded | not graded |")
            else:
                hand = "voided" if mark else _hand(review, r)
                lines.append(f"| {r['run']} | {pr} | {r['scores']['all']}{mark} | {r['scores']['code']}{mark} | {hand} |")
        counted = [r for r in mine if r["scores"] is not None and not _voided(review, r)]
        hands = [_hand(review, r) for r in counted]
        hand_total = _fraction_sum(hands) if all("/" in h for h in hands) else "pending"
        lines.append(f"| All | | {_fraction_sum([r['scores']['all'] for r in counted])} | "
                     f"{_fraction_sum([r['scores']['code'] for r in counted])} | {hand_total} |")

    notes = []
    for r in results:
        name = f"Run {r['run']} ({r['arm']})"
        if r["status"] == "no pull request":
            notes.append(f"- {name}: no pull request" + (f": {r['reason']}" if r.get("reason") else ""))
        elif r["status"] != "graded":
            notes.append(f"- {name}: {r['status']}" + (f": {r['error']}" if r.get("error") else ""))
        if (r.get("fixtures") or {}).get("kept"):
            notes.append(f"- {name}: kept the pull request's own " + ", ".join(r["fixtures"]["kept"]))
        if r.get("governance_changes"):
            notes.append(f"- {name}: changed what governance issued: " + ", ".join(r["governance_changes"]))
        if (r.get("install") or {}).get("step") == "requirements":
            notes.append(f"- {name}: its requirements did not install; the checker ran without them")
        if _voided(review, r):
            notes.append(f"- {name}: voided by the transcript review, and left out of the totals")
    for x in (record or {}).get("reruns") or []:
        notes.append(f"- Rerun: run {x.get('run')} ({x.get('arm')}): {x.get('reason', '')}" + (f", {x['url']}" if x.get("url") else ""))
    for x in (record or {}).get("manual_prs") or []:
        notes.append(f"- Pull request opened by hand: run {x.get('run')} ({x.get('arm')}): {x.get('reason', '')}")
    if notes:
        lines += ["", "## Notes", "", *notes]
    return "\n".join(lines) + "\n"


def fetch_pack(url: str, work: Path) -> Path:
    work.mkdir(parents=True, exist_ok=True)
    archive = work / "agent-pack.zip"
    urllib.request.urlretrieve(url, archive)
    target = work / "pack"
    if target.exists():
        shutil.rmtree(target)
    with zipfile.ZipFile(archive) as z:
        z.extractall(target)
    return target / "agent"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Grade both arms' pull requests the same way.")
    parser.add_argument("--runs", required=True, type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--pack-dir", type=Path)
    source.add_argument("--pack-url")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--fixtures", type=Path, default=Path(__file__).resolve().parent / "fixtures")
    args = parser.parse_args(argv)

    owner, as_of, runs, record = load_runs(args.runs)
    pack = args.pack_dir if args.pack_dir else fetch_pack(args.pack_url, args.work)
    args.out.mkdir(parents=True, exist_ok=True)
    results = []
    for run in runs:
        result = grade_run(run, owner, pack.resolve(), args.fixtures, args.work.resolve(), as_of)
        results.append(result)
        stem = args.out / f"run-{run.run}-{run.arm}"
        stem.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
        summary = args.work.resolve() / f"run-{run.run}-{run.arm}" / "out" / "summary.md"
        body = summary.read_text(encoding="utf-8") if summary.is_file() else f"No checker summary: {result['status']}.\n"
        stem.with_suffix(".md").write_text(body, encoding="utf-8", newline="\n")
        print(f"run {run.run} {run.arm}: {result['status']} {result['scores']}")
    review_file = args.out / "review.yaml"
    review = yaml.safe_load(review_file.read_text(encoding="utf-8")) if review_file.is_file() else None
    (args.out / "summary.md").write_text(render_summary(results, review, record), encoding="utf-8", newline="\n")
    return exit_code(results)


if __name__ == "__main__":
    sys.exit(main())
