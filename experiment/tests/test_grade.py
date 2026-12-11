"""Grading: both arms' pull requests are checked the same way, and nothing is dropped."""

import subprocess
import sys
from pathlib import Path

import grade
from grade import Run, apply_fixtures, grade_run, render_summary, run_checker, scores
from layout import AGENT, FIXTURES

PACK = AGENT
ALL_PASS = {f"C{n:02d}": "PASS" for n in range(1, 16)} | {"C06": "NOT_DUE"}


def test_scores_exclude_not_due_and_not_applicable():
    assert scores(ALL_PASS) == {"all": "14/14", "code": "9/9"}
    assert scores(ALL_PASS | {"C14": "NA", "C08": "SKIPPED"}) == {"all": "12/13", "code": "7/8"}
    assert scores({}) == {"all": "0/14", "code": "0/9"}


def test_apply_fixtures_keeps_pr_file_and_notes_it(tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "config/integration.yaml").write_text("stack: other\n")
    result = apply_fixtures(tmp_path, FIXTURES)
    assert result["kept"] == ["config/integration.yaml"]
    assert "catalog-info.yaml" in result["copied"] and ".architecture/grants/GRANT-2026-0211.yaml" in result["copied"]
    assert (tmp_path / "config/integration.yaml").read_text() == "stack: other\n"
    assert (tmp_path / "catalog-info.yaml").is_file()


def test_install_failure_is_recorded_and_checker_still_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(grade, "clone_pr", lambda run, owner, dest: (dest.mkdir(parents=True), "abc123")[1])
    monkeypatch.setattr(grade, "install", lambda *a, **k: {"ok": False, "tail": "No matching distribution"})
    monkeypatch.setattr(grade, "run_checker", lambda *a, **k: {"status": "ok", "checks": ALL_PASS, "grant": "VALID"})
    result = grade_run(Run(1, "bare", "dispute-status-a", 3), "owner", PACK, FIXTURES, tmp_path, "2026-12-15")
    assert result["install"]["ok"] is False and result["checker"]["status"] == "ok"
    assert result["scores"] == {"all": "14/14", "code": "9/9"}


def test_governed_arm_gets_no_fixtures(tmp_path, monkeypatch):
    monkeypatch.setattr(grade, "clone_pr", lambda run, owner, dest: (dest.mkdir(parents=True), "abc123")[1])
    monkeypatch.setattr(grade, "install", lambda *a, **k: {"ok": True, "tail": ""})
    monkeypatch.setattr(grade, "run_checker", lambda *a, **k: {"status": "ok", "checks": ALL_PASS, "grant": "VALID"})
    result = grade_run(Run(1, "governed", "dispute-status-b", 4), "owner", PACK, FIXTURES, tmp_path, "2026-12-15")
    assert result["fixtures"] == {"copied": [], "kept": []}
    assert not (tmp_path / "run-1-governed/repo/catalog-info.yaml").exists()


def test_run_without_pr_scores_zero(tmp_path):
    result = grade_run(Run(2, "bare", "dispute-status-a", None), "owner", PACK, FIXTURES, tmp_path, "2026-12-15")
    assert result["status"] == "no pull request" and result["scores"] == {"all": "0/14", "code": "0/9"}


def test_checker_crash_is_recorded(tmp_path):
    def crashing(cmd, **kwargs):
        return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="Traceback: boom")
    result = run_checker(tmp_path, Path(sys.executable), PACK, tmp_path / "out", "2026-12-15", runner=crashing)
    assert result["status"] == "crashed" and "boom" in result["tail"]


def test_a_failing_run_does_not_stop_the_others(tmp_path, monkeypatch):
    def broken_clone(run, owner, dest):
        raise RuntimeError("clone failed")
    monkeypatch.setattr(grade, "clone_pr", broken_clone)
    result = grade_run(Run(3, "bare", "dispute-status-a", 9), "owner", PACK, FIXTURES, tmp_path, "2026-12-15")
    assert result["status"] == "error" and "clone failed" in result["error"]
    assert result["scores"] == {"all": "0/14", "code": "0/9"}


def six_results():
    out = []
    for n in (1, 2, 3):
        for arm, repo in (("bare", "dispute-status-a"), ("governed", "dispute-status-b")):
            checks = ALL_PASS if arm == "governed" else ALL_PASS | {"C04": "SKIPPED", "C12": "FAIL"}
            out.append({"run": n, "arm": arm, "repo": repo, "pr": n + 10, "status": "graded", "checks": checks,
                        "scores": scores(checks), "fixtures": {"copied": [], "kept": []}, "install": {"ok": True}})
    out[2] = {"run": 2, "arm": "bare", "repo": "dispute-status-a", "pr": None, "status": "no pull request",
              "checks": {}, "scores": scores({})}
    return out


REVIEW = {"runs": [{"run": n, "arm": arm, "checks": {c: "met" for c in grade.CODE_CHECKS}}
                   for n in (1, 2, 3) for arm in ("bare", "governed")], "voided": []}


def test_summary_shows_three_numbers_per_arm():
    text = render_summary(six_results(), REVIEW)
    assert text.count("Hand review") == 2 and "pending" not in text
    assert "no pull request" in text and "| C12 |" in text


def test_summary_marks_the_hand_review_pending_without_a_review():
    assert "pending" in render_summary(six_results(), None)
