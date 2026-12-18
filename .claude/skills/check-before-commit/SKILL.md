---
name: check-before-commit
description: Run the tests, show what changed, and write a commit message. Use before every git commit.
disable-model-invocation: true
allowed-tools: Bash(uv run pytest*) Bash(git status*) Bash(git diff*)
---

Do these steps in order. Stop and report if any step fails.

1. Run `uv run pytest -q`. If any test fails, show the failing test name and the error, and stop. Do not commit.
2. Run `git status` and list every changed or new file.
3. Flag anything that should not be committed: `.env` files, API keys or tokens, `data/` files, `.venv`, large files over 5 MB.
4. Run `git diff` and summarise the change in 3 short bullet points a beginner can follow.
5. Suggest one commit message: under 60 characters, starting with a verb ("Add", "Fix", "Update").

Do not run `git commit` or `git push` yourself. The human does that.
