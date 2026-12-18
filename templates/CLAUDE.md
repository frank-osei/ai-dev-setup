# Project guide for AI coding agents

Copy this file into the root of a project as `CLAUDE.md` (Claude Code) or `AGENTS.md` (OpenCode, Copilot and others). Fill in the parts in [brackets].

## What this project is

[One or two sentences: what it does and who it is for.]

## How to run it

- Install: `uv sync --extra dev`
- Tests: `uv run pytest -q`
- Run: [command]

## Rules

- I am learning. Explain any change in plain words, one step at a time.
- Write or update a test for every behaviour you change. Run the tests before you say you are done.
- Tests must never use the internet. Fake network calls with `monkeypatch`.
- Make the smallest change that does the job. Do not reformat, rename or "tidy" unrelated code.
- Never commit, push, delete files or install new packages without asking me first.
- Never put secrets (API keys, tokens, passwords) in code or in git. Use environment variables.
- [Project-specific rule, for example: "never use print() in the MCP server; use the log object".]

## Data

- [Where the data comes from, its licence, and how to get it.]
- Data files are not committed. They are listed in `.gitignore`.

## Writing style for docs and READMEs

Short sentences. Plain words. Contractions are fine. No em dashes. No buzzwords such as "leverage", "seamless", "robust" or "unlock". Give concrete numbers with their units.
