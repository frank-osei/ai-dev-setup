---
name: explain-file
description: Explain a code file to a beginner, then ask 3 questions to check understanding. Use when the human asks what a file does.
argument-hint: [file-path]
allowed-tools: Read
---

Explain the file `$ARGUMENTS` to someone who is new to coding.

1. One sentence: what the file does and why it exists.
2. A table with two columns, "Part" and "What it does", one row per function or important block.
3. Any rule a beginner could break by accident (for example "never use print() in an MCP server").
4. Three short questions that check understanding. Ask them one at a time and wait for each answer.

Use plain English, short sentences and no jargon without a one-line definition. Do not change any file.
