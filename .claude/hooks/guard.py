"""Stops risky commands before they run. This is ordinary code, so a prompt cannot talk it round.

Claude Code sends the planned command as JSON. Exit code 2 blocks it and returns the reason.
"""

import json
import re
import subprocess
import sys

RULES = [
    (r"\bgit\b[^|;&\n]*\bpush\b[^|;&\n]*(\s--force\b|\s-f\b|\s--force-with-lease\b|\s\+)",
     "Force pushing can erase other people's work."),
    (r"\bgit\b[^|;&\n]*\bpush\b[^|;&\n]*[\s:/]main\b",
     "Nobody pushes straight to main. Open a pull request."),
    (r"\bgh\s+pr\s+merge\b|\bgh\s+api\b[^|;&\n]*/merge\b",
     "A person approves and merges pull requests."),
    (r"\bgh\s+api\b[^|;&\n]*pending_deployments",
     "A person approves deployments."),
    (r"(?<![\w.])\.env\b(?!\.example)",
     "Secret files are off limits."),
    (r"\brm\s+-\w*[rR]|\bRemove-Item\b[^|;&\n]*-Recurse",
     "Deleting folders needs a person."),
]


def current_branch(folder: str | None) -> str:
    result = subprocess.run(
        ["git", "branch", "--show-current"], cwd=folder, capture_output=True, text=True
    )
    return result.stdout.strip()


def reason_to_block(command: str, folder: str | None = None) -> str | None:
    for pattern, reason in RULES:
        if re.search(pattern, command):
            return reason
    push = re.search(r"\bgit\b[^|;&\n]*\bpush\b([^|;&\n]*)", command)
    names_a_branch = push and len([w for w in push[1].split() if not w.startswith("-")]) > 1
    if push and not names_a_branch and current_branch(folder) == "main":
        return "You are on main. Nobody pushes straight to main. Open a pull request."
    return None


if __name__ == "__main__":
    event = json.load(sys.stdin)
    reason = reason_to_block(event.get("tool_input", {}).get("command", ""), event.get("cwd"))
    if reason:
        print(f"Blocked by team rule: {reason}", file=sys.stderr)
        sys.exit(2)
