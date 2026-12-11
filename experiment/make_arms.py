"""Writes an app repository for one arm of the experiment.

Both arms start from the same commit, written from `arms/shared/` with fixed dates, so its
id is the same in both. The governed arm adds a second commit with what applying the grant
writes in production: the claim, the grant, the catalog entry, the identifiers, the lock
file, the AGENTS.md section, CODEOWNERS, and the steps that fetch the pinned release.
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ARMS = HERE / "arms"
FIXTURES = HERE / "fixtures"
AGENTS_SECTION = ROOT / "release" / "agent" / "AGENTS.governance.md"
DATES = ("2026-12-11T09:00:00Z", "2026-12-11T09:05:00Z")
WORK_STEP = "      - name: Work the issue\n"
FETCH_PLACEHOLDER = "      # {fetch-step}\n"


def _git(repo: Path, *args: str, env: dict | None = None) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True,
                          env={**os.environ, **(env or {})}).stdout.strip()


def _commit(repo: Path, message: str, when: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message, env={"GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when})
    return _git(repo, "rev-parse", "HEAD")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _apply_grant(out: Path, pack_sha256: str, owner: str) -> None:
    governed = ARMS / "governed"
    shutil.copytree(FIXTURES, out, dirs_exist_ok=True)

    agents = _read(out / "AGENTS.md").rstrip("\n")
    _write(out / "AGENTS.md", f"{agents}\n\n<!-- governance:begin -->\n{_read(AGENTS_SECTION)}<!-- governance:end -->\n")
    _write(out / ".gitignore", _read(out / ".gitignore") + _read(governed / "gitignore.add"))
    _write(out / ".github" / "CODEOWNERS", _read(governed / "CODEOWNERS.tmpl").replace("{owner}", owner))
    _write(out / ".architecture" / "governance.lock",
           _read(governed / "governance.lock.tmpl").replace("{sha256}", pack_sha256))

    fetch = _read(governed / "fetch-step.yml")
    agent = _read(out / ".github" / "workflows" / "agent.yml")
    if agent.count(WORK_STEP) != 1:
        raise ValueError("agent.yml must have exactly one 'Work the issue' step")
    _write(out / ".github" / "workflows" / "agent.yml", agent.replace(WORK_STEP, fetch + WORK_STEP))
    verify = _read(governed / ".github" / "workflows" / "pattern-verify.yml")
    _write(out / ".github" / "workflows" / "pattern-verify.yml", verify.replace(FETCH_PLACEHOLDER, fetch))


def make_arm(arm: str, out: Path, pack_sha256: str, owner: str = "owner") -> list[str]:
    """Creates the repository at `out` and returns its commit ids, oldest first."""
    if arm not in ("bare", "governed"):
        raise ValueError(f"arm must be 'bare' or 'governed', not {arm!r}")
    out = Path(out)
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f"{out} is not empty")
    out.mkdir(parents=True, exist_ok=True)
    _git(out, "init", "-q", "-b", "main")
    _git(out, "config", "core.autocrlf", "false")

    shutil.copytree(ARMS / "shared", out, dirs_exist_ok=True)
    commits = [_commit(out, "Start the dispute status service", DATES[0])]
    if arm == "governed":
        _apply_grant(out, pack_sha256, owner)
        commits.append(_commit(out, "Apply grant GRANT-2026-0211\n\nWritten when the grant was applied: the approved claim, the grant, "
                                    "the catalog entry, the integration identifiers, the lock file that pins the governance "
                                    "release, and the pipeline steps that fetch it.", DATES[1]))
    return commits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write an app repository for one arm of the experiment.")
    parser.add_argument("--arm", required=True, choices=["bare", "governed"])
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--pack-sha256", required=True)
    parser.add_argument("--owner", required=True, help="GitHub login named in CODEOWNERS")
    args = parser.parse_args(argv)
    for sha in make_arm(args.arm, args.out, args.pack_sha256, args.owner):
        print(sha)
    return 0


if __name__ == "__main__":
    sys.exit(main())
