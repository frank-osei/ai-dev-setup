"""PostToolUse hook: after the agent edits a Python file, check it still parses.

Claude Code runs this after every Edit or Write. If the edited file is a .py
file with a syntax error, we print the error and exit with code 2. The edit has
already happened, so this cannot undo it, but the agent sees the error at once
and fixes it instead of moving on.
"""

import ast
import json
import sys
from pathlib import Path


def syntax_error(path: Path) -> str | None:
    """Return a short error message if the file is not valid Python."""
    try:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        return f"{path.name} line {exc.lineno}: {exc.msg}"
    return None


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # nothing we can check
    file_path = (data.get("tool_input") or {}).get("file_path", "")
    path = Path(file_path)
    if path.suffix != ".py" or not path.exists():
        return 0
    error = syntax_error(path)
    if error:
        print(f"Syntax error after your edit: {error}. Fix it before continuing.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
