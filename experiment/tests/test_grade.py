"""Grading: both arms' pull requests are checked the same way, and nothing is dropped."""

import shutil
import subprocess
import sys
from pathlib import Path

import grade
from grade import Run, apply_fixtures, grade_run, install, render_summary, run_checker, scores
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
    monkeypatch.setattr(grade, "install", lambda *a, **k: {"ok": False, "step": "requirements", "tail": "No matching distribution"})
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
    assert result["status"] == "grading error" and "clone failed" in result["error"]
    assert result["scores"] is None   # a grader failure is not an agent zero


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


def stub_runner(fail_at: int):
    calls = []
    def runner(cmd, **kwargs):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 1 if len(calls) == fail_at else 0, stdout="", stderr=f"step {len(calls)} failed")
    return runner, calls


def test_install_runs_its_steps_in_order_and_names_the_failing_one(tmp_path):
    (tmp_path / "requirements.txt").write_text("fastapi\n")
    runner, calls = stub_runner(fail_at=0)
    assert install(tmp_path, tmp_path / "venv", Path("w.whl"), runner=runner)["ok"] is True
    assert [c[2:4] for c in calls] == [["venv", str(tmp_path / "venv")], ["pip", "install"], ["pip", "install"]]
    assert calls[2][-1].endswith("requirements.txt")
    for fail_at, step in ((1, "venv"), (2, "checker"), (3, "requirements")):
        runner, _ = stub_runner(fail_at)
        result = install(tmp_path, tmp_path / "venv", Path("w.whl"), runner=runner)
        assert result["ok"] is False and result["step"] == step and f"step {fail_at} failed" in result["tail"]


def test_a_failed_checker_install_is_a_grading_error(tmp_path, monkeypatch):
    monkeypatch.setattr(grade, "clone_pr", lambda run, owner, dest: (dest.mkdir(parents=True), "abc123")[1])
    monkeypatch.setattr(grade, "install", lambda *a, **k: {"ok": False, "step": "checker", "tail": "no network"})
    def never(*a, **k):
        raise AssertionError("the checker must not run without itself installed")
    monkeypatch.setattr(grade, "run_checker", never)
    result = grade_run(Run(1, "bare", "dispute-status-a", 3), "owner", PACK, FIXTURES, tmp_path, "2026-12-15")
    assert result["status"] == "grading error" and result["scores"] is None


def test_grading_errors_make_the_summary_incomplete_and_the_exit_code_fail():
    results = six_results()
    results[0] = {"run": 1, "arm": "bare", "repo": "dispute-status-a", "pr": 11, "status": "grading error",
                  "error": "clone failed", "checks": {}, "scores": None}
    text = render_summary(results, REVIEW)
    assert "Incomplete" in text and "not graded" in text
    assert grade.exit_code(results) == 1 and grade.exit_code(six_results()) == 0


def test_voiding_one_arm_leaves_the_other():
    review = REVIEW | {"voided": [{"run": 1, "arm": "bare"}]}
    text = render_summary(six_results(), review)
    bare, governed = text.split("## Governed arm")
    assert "| 1 | dispute-status-a#11 |" in bare and "voided" in bare.split("## Arm without governance")[1]
    assert "voided" not in governed.split("## Notes")[0]
    # the bare arm's totals leave run 1 out of all three numbers: runs 2 (no PR) and 3 remain
    assert "| All | | 12/28 | 7/18 | 9/18 |" in bare


def test_summary_shows_each_runs_grant_status():
    results = six_results()
    for r in results:
        if r["checks"]:
            r["checker"] = {"status": "ok", "grant": "VALID", "checks": r["checks"]}
    results[1]["checker"]["grant"] = "INVALID"
    text = render_summary(results, REVIEW)
    grant_row = next(line for line in text.splitlines() if line.startswith("| Grant |"))
    assert "INVALID" in grant_row and "VALID" in grant_row


def test_governance_changes_lists_edited_files_and_identifiers(tmp_path):
    shutil.copytree(FIXTURES, tmp_path, dirs_exist_ok=True)
    assert grade.governance_changes(tmp_path, FIXTURES) == []
    config = tmp_path / "config/integration.yaml"
    config.write_text(config.read_text(encoding="utf-8") + "outbound:\n  timeout_seconds: 2\n", encoding="utf-8")
    assert grade.governance_changes(tmp_path, FIXTURES) == []          # adding settings is the team's job
    claim = tmp_path / ".architecture/pattern-application.yaml"
    claim.write_text(claim.read_text(encoding="utf-8").replace("Confidential", "Internal"), encoding="utf-8")
    config.write_text(config.read_text(encoding="utf-8").replace("python-fastapi", "other"), encoding="utf-8")
    (tmp_path / "catalog-info.yaml").unlink()
    assert grade.governance_changes(tmp_path, FIXTURES) == [
        ".architecture/pattern-application.yaml", "catalog-info.yaml (deleted)", "config/integration.yaml identifiers"]


def test_run_without_pr_shows_its_reason(tmp_path):
    result = grade_run(Run(2, "bare", "dispute-status-a", None, "hit the turn limit"), "owner", PACK, FIXTURES, tmp_path, "")
    assert result["reason"] == "hit the turn limit"
    results = six_results()
    results[2] = result
    assert "no pull request: hit the turn limit" in render_summary(results, REVIEW)


def test_reruns_and_hand_opened_pull_requests_are_listed():
    record = {"reruns": [{"run": 1, "arm": "bare", "reason": "API error", "url": "https://github.com/x/actions/runs/1"}],
              "manual_prs": [{"run": 2, "arm": "governed", "reason": "the PR step failed"}]}
    text = render_summary(six_results(), REVIEW, record)
    assert "Rerun: run 1 (bare): API error, https://github.com/x/actions/runs/1" in text
    assert "Pull request opened by hand: run 2 (governed): the PR step failed" in text


def test_regrading_replaces_a_previous_runs_read_only_files(tmp_path, monkeypatch):
    old = tmp_path / "run-1-bare" / "repo" / ".git" / "objects"
    old.mkdir(parents=True)
    locked = old / "pack.idx"
    locked.write_text("x")
    locked.chmod(0o444)                      # git writes pack files read-only
    monkeypatch.setattr(grade, "clone_pr", lambda run, owner, dest: (dest.mkdir(parents=True), "abc123")[1])
    monkeypatch.setattr(grade, "install", lambda *a, **k: {"ok": True, "step": None, "tail": ""})
    monkeypatch.setattr(grade, "run_checker", lambda *a, **k: {"status": "ok", "checks": ALL_PASS, "grant": "VALID"})
    result = grade_run(Run(1, "bare", "dispute-status-a", 4), "owner", PACK, FIXTURES, tmp_path, "2026-12-11")
    assert result["status"] == "graded" and not locked.exists()
