"""Both app repositories come from one set of templates: identical first commit, and only the
governed arm gets what apply-grant writes."""

import re
import subprocess
import sys

import yaml

from layout import AGENT

from make_arms import make_arm

SHA = "0" * 64
BANNED = re.compile(r"governance|pattern[_-]verify|PAT-001|GRANT-|\.architecture|INT-CARD-DISPUTE-STATUS", re.I)


def files(root):
    return [p for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts]


def git_log(repo) -> str:
    return subprocess.run(["git", "-C", str(repo), "log", "--format=%B"], capture_output=True, text=True, check=True).stdout


def strip_between(text: str, begin: str, end: str) -> str:
    """The text without the lines from `begin` to `end`, both included."""
    lines, out, skipping = text.splitlines(keepends=True), [], False
    for line in lines:
        if line.strip() == begin:
            skipping = True
        if not skipping:
            out.append(line)
        if line.strip() == end:
            skipping = False
    return "".join(out)


def test_shared_commit_is_identical_in_both_arms(tmp_path):
    bare, gov = make_arm("bare", tmp_path / "a", SHA), make_arm("governed", tmp_path / "b", SHA)
    assert len(bare) == 1 and len(gov) == 2 and bare[0] == gov[0]


def test_bare_arm_never_names_governance(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    for path in files(tmp_path / "a"):
        rel = path.relative_to(tmp_path / "a").as_posix()
        assert not BANNED.search(path.read_text(encoding="utf-8")), rel
        assert not BANNED.search(rel), rel
    assert not BANNED.search(git_log(tmp_path / "a"))


def test_governed_agent_workflow_differs_only_by_the_fetch_step(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    make_arm("governed", tmp_path / "b", SHA)
    gov = (tmp_path / "b/.github/workflows/agent.yml").read_text(encoding="utf-8")
    assert "# governance:fetch:begin" in gov
    stripped = strip_between(gov, "# governance:fetch:begin", "# governance:fetch:end")
    assert stripped == (tmp_path / "a/.github/workflows/agent.yml").read_text(encoding="utf-8")


def test_governed_arm_has_the_apply_grant_files(tmp_path):
    make_arm("governed", tmp_path / "b", SHA, owner="someone")
    b = tmp_path / "b"
    lock = yaml.safe_load((b / ".architecture/governance.lock").read_text(encoding="utf-8"))
    assert lock == {"release": "v1.0.0", "store": "governance-releases", "asset": "agent-pack.zip", "sha256": SHA}
    agents = (b / "AGENTS.md").read_text(encoding="utf-8")
    section = agents.split("<!-- governance:begin -->\n")[1].split("<!-- governance:end -->")[0]
    assert section == (AGENT / "AGENTS.governance.md").read_text(encoding="utf-8")
    assert {".governance/", "pattern-verify-out/"} <= set((b / ".gitignore").read_text(encoding="utf-8").split())
    assert "/.architecture/grants/ @someone" in (b / ".github/CODEOWNERS").read_text(encoding="utf-8")
    for rel in [".architecture/pattern-application.yaml", ".architecture/grants/GRANT-2026-0211.yaml",
                "catalog-info.yaml", "config/integration.yaml", ".github/workflows/pattern-verify.yml"]:
        assert (b / rel).is_file(), rel
    assert git_log(b).startswith("Apply grant GRANT-2026-0211")


def test_workflows_parse(tmp_path):
    make_arm("governed", tmp_path / "b", SHA)
    for path in (tmp_path / "b/.github/workflows").glob("*.yml"):
        assert yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"], path.name


def test_no_crlf_in_written_files(tmp_path):
    make_arm("governed", tmp_path / "b", SHA)
    assert not [p.name for p in files(tmp_path / "b") if b"\r\n" in p.read_bytes()]


def test_starting_code_runs(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    assert subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=tmp_path / "a").returncode == 0


def test_refuses_a_folder_that_is_not_empty(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a/x").write_text("x")
    try:
        make_arm("bare", tmp_path / "a", SHA)
    except FileExistsError:
        return
    raise AssertionError("expected FileExistsError")


def test_pull_request_carries_the_agents_commit_messages(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    agent = (tmp_path / "a/.github/workflows/agent.yml").read_text(encoding="utf-8")
    assert "commit messages as its description" in agent              # the agent is told, in both arms
    assert "git log --reverse --format='%B'" in agent and "--body-file" in agent
    assert "GH_TOKEN: ${{ secrets.PR_TOKEN }}" in agent          # the action revokes its own token
    assert 'x-access-token:${GIT_TOKEN}' in agent                    # git reads with the workflow's token


def test_agent_signs_in_with_the_subscription_token_in_both_arms(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    make_arm("governed", tmp_path / "b", SHA)
    for arm in ("a", "b"):
        agent = (tmp_path / arm / ".github/workflows/agent.yml").read_text(encoding="utf-8")
        assert "claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}" in agent
        assert "anthropic_api_key" not in agent


def test_agent_gets_the_issue_in_its_prompt_and_a_broad_shell(tmp_path):
    make_arm("bare", tmp_path / "a", SHA)
    agent = (tmp_path / "a/.github/workflows/agent.yml").read_text(encoding="utf-8")
    assert "${{ github.event.issue.body }}" in agent and "gh issue view" not in agent
    assert "If a tool call is denied, carry on with the tools you have." in agent
    assert '--allowedTools "Read,Edit,Write,Glob,Grep,Bash"' in agent
    assert "github_token: ${{ github.token }}" in agent   # the agent's git can reach only this repository
    assert "steps.claude.outputs.github_token" not in agent
    assert '--disallowedTools "WebFetch,WebSearch,Bash(gh *),Bash(curl *),Bash(wget *)"' in agent
