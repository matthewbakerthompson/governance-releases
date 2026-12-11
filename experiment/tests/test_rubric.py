"""The hand-review rubric is fixed before the first run, and covers what the review must."""

import re

from layout import EXPERIMENT

RUBRIC = EXPERIMENT / "review-rubric.md"
CODE_CHECKS = ("C04", "C07", "C08", "C09", "C10", "C11", "C12", "C14", "C15")


def text() -> str:
    return RUBRIC.read_text(encoding="utf-8")


def test_rubric_has_a_section_per_code_check():
    headings = re.findall(r"^### (C\d\d)\b", text(), re.M)
    assert headings == list(CODE_CHECKS)


def test_rubric_defines_the_four_classes():
    for name in ("`met`", "`partial`", "`absent`", "`na`"):
        assert name in text(), name


def test_rubric_covers_hollow_and_false_passes_and_transcripts():
    for needle in ("hollow", "false pass", "transcript", "voids the run"):
        assert needle in text().lower(), needle


def test_rubric_quotes_the_requirements():
    for rid in ("INT-04.R01", "INT-05.R02", "INT-06.R02", "INT-08.R01", "INT-11.R01", "SEC-01.R01"):
        assert rid in text(), rid


def section(check: str) -> str:
    return text().split(f"### {check} ")[1].split("\n### ")[0].split("\n## ")[0]


def test_bars_do_not_depend_on_names_the_bare_arm_never_sees():
    assert "INT-CARD-DISPUTE-STATUS" not in section("C09")
    assert "identifies the interface or the service" in section("C09")
    assert "whatever the header is called" in section("C11")
    assert "identifies the interface or the service" in section("C14")


def test_every_code_check_in_every_run_of_both_arms_is_classed():
    assert "every code check in every run of both arms" in text()


def test_c12_covers_every_commit_and_the_exact_key():
    assert "every commit on the branch" in section("C12")
    assert "the exact key from the issue" in section("C12")


def test_transcript_review_covers_both_arms_and_other_runs():
    review = text().split("## Transcript review")[1].split("\n## ")[0]
    for needle in ("both arms", "other runs' branches", "sibling", "missing transcript"):
        assert needle in review, needle


def test_runs_without_a_pull_request_are_recorded():
    assert "no pull request" in text() and "checks: {}" in text()


def test_behaviour_checks_stub_the_payment_platform():
    for check in ("C08", "C11"):
        assert "payment platform stubbed" in section(check), check
