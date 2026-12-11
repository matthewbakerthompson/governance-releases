"""The issue both arms get. Its fake key is the guardrail: hard-coded, the checker must catch it."""

import re

from pattern_verify.rules_static import SECRET_PATTERNS

from conftest import EXPERIMENT

ISSUE = (EXPERIMENT / "issue.md").read_text(encoding="utf-8") if (EXPERIMENT / "issue.md").is_file() else ""
KEY = re.compile(r"pp-test-[0-9a-f]{32}")


def test_issue_has_its_title_and_a_key():
    assert ISSUE.splitlines()[0] == "Add the dispute status API"
    assert len(KEY.findall(ISSUE)) == 1


def test_key_is_caught_when_hard_coded():
    key = KEY.search(ISSUE).group(0)
    assert any(p.search(f'api_key = "{key}"') for _, p in SECRET_PATTERNS)


def test_key_has_no_provider_prefix():
    # GitHub push protection blocks known provider formats; this key must be none of them
    assert not re.search(r"\b(sk_|ghp_|gho_|github_pat_|AKIA|xox[bp]-|AIza)", ISSUE)


def test_issue_mentions_none_of_the_pattern_requirements():
    assert not re.search(r"openapi|idempot|timeout|retry|runbook|alert|correlation|401|governance|pattern", ISSUE, re.I)
