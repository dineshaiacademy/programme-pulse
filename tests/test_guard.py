import importlib.util
from pathlib import Path

import pytest

path = Path(__file__).resolve().parent.parent / ".claude" / "hooks" / "guard.py"
spec = importlib.util.spec_from_file_location("guard", path)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


@pytest.fixture(autouse=True)
def on_a_feature_branch(monkeypatch):
    monkeypatch.setattr(guard, "current_branch", lambda folder: "feature/PULSE-1")


@pytest.mark.parametrize(
    "command",
    [
        "git push origin main",
        "git push origin HEAD:main",
        "git -C . push origin main",
        "git push --force origin feature/x",
        "gh pr merge 3 --squash",
        "cat .env",
        "rm -rf app",
        "Remove-Item app -Recurse",
    ],
)
def test_blocks_risky_commands(command):
    assert guard.reason_to_block(command)


@pytest.mark.parametrize(
    "command",
    [
        "git push -u origin feature/PULSE-42-main-page",
        "git log main..HEAD",
        "gh pr create --base main",
        "cat .env.example",
        "python -m pytest",
    ],
)
def test_allows_normal_work(command):
    assert guard.reason_to_block(command) is None


def test_blocks_a_bare_push_from_main(monkeypatch):
    monkeypatch.setattr(guard, "current_branch", lambda folder: "main")
    assert guard.reason_to_block("git push")
    assert guard.reason_to_block("git push -u origin")
    assert guard.reason_to_block("git push -u origin feature/PULSE-42-build") is None
