import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

AGM = Path(os.environ.get("GS_AGM", "C:/dev/architecture/architecture-governance-method"))
DSP = Path(os.environ.get("GS_DSP", "C:/dev/architecture/docs-studio-publish"))
AM = Path(os.environ.get("GS_AM", "C:/dev/architecture/ArchitectureMethod/.claude/worktrees/governance-repo-ai-article-bcf403"))
RELEASE = ROOT / "release"
AGENT = RELEASE / "agent"

needs_sources = pytest.mark.skipif(
    not (AGM.is_dir() and DSP.is_dir() and AM.is_dir()),
    reason="regeneration needs local checkouts of the governance repository, docs-studio-publish and ArchitectureMethod",
)
