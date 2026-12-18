# How to run a fair shootout

## Before you start

In the Week 1 repo (`ghana-health-access-mcp`), make sure everything is committed and tests pass:

```powershell
git status
uv run pytest -q
```

Note the commit you start from:

```powershell
git log -1 --oneline
```

## For each agent

1. Go back to the starting point and make a fresh branch:

   ```powershell
   git checkout main
   git checkout -b shootout/<agent-name>
   ```

   Use `claude-code`, `copilot` or `opencode` as the name.

2. Start a **new** chat or session in the agent, so it has no memory of earlier runs.
3. Start a timer. Paste the prompt from `TASK.md`. Stop the timer when the agent says it is done.
4. Approve tool calls when asked, but **do not give hints**. If the agent gets stuck, you may send one follow-up message. Count it.
5. Run the tests yourself, even if the agent says they pass:

   ```powershell
   uv run pytest -q
   git diff --stat main
   ```

6. Fill in one row of `results.csv`.
7. Commit the agent's work on its branch so you keep it as evidence:

   ```powershell
   git add .
   git commit -m "Shootout: <agent-name> attempt"
   ```

## Scoring each run

| Column | How to fill it |
| --- | --- |
| minutes | Time from pasting the prompt to "done" |
| follow_ups | Extra messages you had to send (0 is best) |
| tests_pass | yes or no, from **your** pytest run |
| tests_total | The number before "passed" |
| new_field_correct | yes if `hospitals_within_radius` is right on the fixture data |
| files_changed | From `git diff --stat main` |
| unrelated_changes | yes if it touched files the task did not need |
| ran_tests_itself | yes if the agent ran pytest without being asked twice |
| notes | One line: what went well or badly |

## Rules for honesty

- Report every run, including failures. A failed run is a result.
- Same prompt, same starting commit, fresh session, every time.
- Write down the model each agent used (for example "Claude Opus 5.5", "Copilot Fusion", "qwen2.5-coder:7b").
