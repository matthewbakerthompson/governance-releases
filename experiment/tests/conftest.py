import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = ROOT / "experiment"
FIXTURES = EXPERIMENT / "fixtures"
AGENT = ROOT / "release" / "agent"
sys.path.insert(0, str(EXPERIMENT))

AM = Path(os.environ.get("GS_AM", "C:/dev/architecture/ArchitectureMethod/.claude/worktrees/governance-repo-ai-article-bcf403"))
KIT = AM / "examples/pattern-kits/pat-001/dispute-status-api"


def copy_tree(src: Path, dest: Path) -> None:
    shutil.copytree(src, dest, dirs_exist_ok=True)
