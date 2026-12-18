"""Test the two hook scripts the way Claude Code runs them: JSON in, exit code out."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

HOOKS = Path(__file__).resolve().parents[1] / ".claude" / "hooks"


def run_hook(script: str, payload: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HOOKS / script)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize("command", [
    "rm -rf data",
    "rm -fr build",
    "git push --force origin main",
    "git push -f",
    "git reset --hard HEAD~1",
    "git clean -fd",
    "git checkout -- .",
    "Remove-Item -Recurse -Force .\\data",
])
def test_dangerous_commands_are_blocked(command):
    result = run_hook("block_dangerous.py", {"tool_name": "Bash", "tool_input": {"command": command}})
    assert result.returncode == 2
    assert "Blocked" in result.stderr


@pytest.mark.parametrize("command", [
    "uv run pytest -q",
    "git status",
    "git push",
    "rm notes.txt",
    "git checkout -b shootout/claude-code",
])
def test_normal_commands_are_allowed(command):
    result = run_hook("block_dangerous.py", {"tool_name": "Bash", "tool_input": {"command": command}})
    assert result.returncode == 0


def test_bad_input_is_blocked():
    result = subprocess.run(
        [sys.executable, str(HOOKS / "block_dangerous.py")],
        input="not json", capture_output=True, text=True,
    )
    assert result.returncode == 2


def test_python_syntax_error_is_reported(tmp_path):
    bad = tmp_path / "bad.py"
    bad.write_text("def broken(:\n    pass\n", encoding="utf-8")
    result = run_hook("check_python.py", {"tool_name": "Edit", "tool_input": {"file_path": str(bad)}})
    assert result.returncode == 2
    assert "bad.py" in result.stderr


def test_valid_python_passes(tmp_path):
    good = tmp_path / "good.py"
    good.write_text("x = 1\n", encoding="utf-8")
    result = run_hook("check_python.py", {"tool_name": "Write", "tool_input": {"file_path": str(good)}})
    assert result.returncode == 0


def test_non_python_files_are_ignored(tmp_path):
    notes = tmp_path / "notes.md"
    notes.write_text("def broken(:", encoding="utf-8")
    result = run_hook("check_python.py", {"tool_name": "Write", "tool_input": {"file_path": str(notes)}})
    assert result.returncode == 0
