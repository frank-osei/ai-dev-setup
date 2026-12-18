"""PreToolUse hook: stop the agent running commands that can destroy work.

Claude Code runs this before every Bash command. It sends the command as JSON
on standard input. If we print a reason and exit with code 2, Claude Code
blocks the command and shows our reason to the agent. Exit 0 means "no
objection", and the normal permission rules apply.
"""

import json
import re
import sys

# Each pattern is a command we never want an agent to run without a human.
DANGEROUS = [
    (r"\brm\s+-[a-z]*r[a-z]*f|\brm\s+-[a-z]*f[a-z]*r", "rm -rf deletes files with no undo"),
    (r"\bRemove-Item\b.*-Recurse", "Remove-Item -Recurse deletes folders with no undo"),
    (r"\bgit\s+push\b.*(--force|-f\b)", "force-push can overwrite work on GitHub"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard throws away uncommitted work"),
    (r"\bgit\s+clean\s+-[a-z]*f", "git clean -f deletes untracked files"),
    (r"\bgit\s+checkout\s+--\s+\.", "git checkout -- . throws away uncommitted work"),
]


def check(command: str) -> str | None:
    """Return a reason if the command is dangerous, otherwise None."""
    for pattern, reason in DANGEROUS:
        if re.search(pattern, command, flags=re.IGNORECASE):
            return reason
    return None


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("Blocked: hook could not read its input", file=sys.stderr)
        return 2
    command = (data.get("tool_input") or {}).get("command", "")
    reason = check(command)
    if reason:
        print(f"Blocked: {reason}. Ask the human to run it if it is really needed.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
