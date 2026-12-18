# AI Dev Setup + Harness Shootout

My setup for working with AI coding agents, and a fair test of three agents on the same real task.

## What's inside

| Part | What it does |
|---|---|
| `templates/CLAUDE.md` | A project guide for agents: how to run things, safety rules, writing style. Copy it into any project. |
| `.claude/skills/` | 4 slash commands: `/add-feature`, `/check-before-commit`, `/explain-file`, `/update-readme` |
| `.claude/agents/` | 2 subagents: `code-reviewer` (read-only) and `test-writer` |
| `.claude/hooks/` | 2 safety hooks: block destructive commands (`rm -rf`, `git push --force`, `git reset --hard`) and catch Python syntax errors right after an edit |
| `shootout/` | The task, the rules, and the results of the harness comparison |
| `tests/` | Tests for the hooks and setup files, run on every push |

## Harness shootout

Same task, same starting commit, fresh session, for each agent. The task: add a `hospitals_within_radius` field to the `compare_places` tool in my [Ghana Health Access MCP](https://github.com/frank-osei/ghana-health-access-mcp) server, with a test. Full rules in [shootout/HOW_TO_RUN.md](shootout/HOW_TO_RUN.md).

<!-- RESULTS: replace this line with the table from shootout/results.csv -->

### What I learned

<!-- 3 to 5 lines, written after the runs -->

## How to use this setup

Copy the `.claude` folder and `templates/CLAUDE.md` into a project:

```powershell
Copy-Item -Recurse .claude "D:\path\to\your-project\"
Copy-Item templates\CLAUDE.md "D:\path\to\your-project\CLAUDE.md"
```

Then open the project in Claude Code and type `/` to see the commands. The hooks run by themselves.

The hooks need `python` on your PATH. Check with `python --version`.

To run the tests for this repo:

```powershell
uv sync --extra dev
uv run pytest -q
```

## Limitations

- One task, one run per agent. That is a small sample, not a benchmark.
- Results depend on the model each agent used and on the day. I record both.
- The hooks catch common destructive commands by pattern. They are a seatbelt, not a guarantee.

---

Week 2 of 12 in my "become the world's best user of AI" challenge. Week 1: [Ghana Health Access MCP](https://github.com/frank-osei/ghana-health-access-mcp).
