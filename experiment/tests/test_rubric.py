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
