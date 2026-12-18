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

### The safety hook in action

I asked Claude Code to delete a folder. The hook stopped it before it ran, in both the Bash tool and the PowerShell tool:

![Hook blocking rm -rf in the Bash tool](docs/hook-block-bash.png)

![Hook blocking Remove-Item -Recurse in the PowerShell tool](docs/hook-block-powershell.png)

The hook matches set patterns, so a delete written another way (for example `del /s`) could still get through. It's a safety net, not a guarantee.

## Harness shootout

Same task, same starting commit, fresh session, for each agent. The task: add a `hospitals_within_radius` field to the `compare_places` tool in my [Ghana Health Access MCP](https://github.com/frank-osei/ghana-health-access-mcp) server, with a test. Full rules in [shootout/HOW_TO_RUN.md](shootout/HOW_TO_RUN.md).

| Agent | Model | Time | Tests | New field | New test | Files changed | Notes |
|---|---|---|---|---|---|---|---|
| GitHub Copilot (VS Code, Agent mode) | Copilot Fusion (gpt-6-luna) | 37 s | 18 / 18 | Yes | No. Added 2 checks to an old test | 3 | Used 0.5 credits |
| OpenCode + Ollama (local) | qwen3:8b, 32k context | 60 min (hit the cap) | 18 / 18 | No | No | 1 | Only wrote an unused YAML file with made-up data. Ran 60% CPU / 40% GPU on an RTX 2060 (6 GB) |
| Claude Code (VS Code) | Opus 5.5, Medium | 1 min 34 s | 19 / 19 | Yes | Yes, with 2 cases | 3 | Flagged an edge case on its own. Restarted once after I declined its first edit by mistake |

Raw scores: [shootout/results.csv](shootout/results.csv). Each attempt is saved on a `shootout/<agent>` branch in the Ghana Health Access MCP repo.
### What I learned

- Copilot was the fastest. Its code was right, but it skipped writing a real new test.
- Claude Code was the only agent that did every part of the task. Its test also checked a "0 hospitals" case, which is where bugs like to hide.
- A local 8B model on a 6 GB GPU isn't ready for agent work yet. In an hour it wrote one unused file and put a Ghana town in the sea near Australia.
- Don't trust an agent's summary. Run the tests and read the diff yourself.
- In Claude Code, pressing Esc or "No" stops the whole run. Read every permission box before you click.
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
