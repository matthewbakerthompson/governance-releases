"""Paths and helpers the experiment tests use."""

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = ROOT / "experiment"
FIXTURES = EXPERIMENT / "fixtures"
AGENT = ROOT / "release" / "agent"

AM = Path(os.environ.get("GS_AM", "C:/dev/architecture/ArchitectureMethod/.claude/worktrees/governance-repo-ai-article-bcf403"))
KIT = AM / "examples/pattern-kits/pat-001/dispute-status-api"


def copy_tree(src: Path, dest: Path) -> None:
    shutil.copytree(src, dest, dirs_exist_ok=True)
